"""Feature extraction. Raw examples always retain the benchmark node order."""
import io
import tarfile
from pathlib import Path

import torch
from torch.nn import functional as F

CLIP_ID = "openai/clip-vit-base-patch32"
CLIP_REV = "3d74acf9a28c67741b2f4f2ea7635f0aaf6f0268"


def pretrained(cls, name, revision, **kwargs):
    try:
        return cls.from_pretrained(name, revision=revision, local_files_only=True, **kwargs)
    except OSError:
        return cls.from_pretrained(name, revision=revision, **kwargs)


@torch.inference_mode()
def encode_clip(texts, ids, archive, device, batch_size):
    from PIL import Image, UnidentifiedImageError
    from transformers import CLIPModel, CLIPProcessor

    model = pretrained(CLIPModel, CLIP_ID, CLIP_REV).eval().to(device)
    processor = pretrained(CLIPProcessor, CLIP_ID, CLIP_REV, use_fast=False)
    shape = (len(ids), model.config.projection_dim)
    text, image = torch.zeros(shape), torch.zeros(shape)
    for start in range(0, len(texts), batch_size):
        strings = texts[start:start + batch_size]
        batch = processor(text=strings, return_tensors="pt", padding=True, truncation=True,
                          max_length=model.config.text_config.max_position_embeddings).to(device)
        text[start:start + len(strings)] = F.normalize(model.get_text_features(**batch)).cpu()
    text[[not s.strip() for s in texts]] = 0
    rows = {str(node): i for i, node in enumerate(ids)}
    seen = set()
    images, indices = [], []

    def flush():
        batch = processor(images=images, return_tensors="pt").to(device)
        image[indices] = F.normalize(model.get_image_features(**batch)).cpu()
        images.clear()
        indices.clear()

    with tarfile.open(archive, "r|gz") as stream:
        for member in stream:
            path = Path(member.name)
            if not member.isfile() or path.suffix.lower() not in {".jpg", ".jpeg", ".png", ".webp"}:
                continue
            if path.stem not in rows:
                continue
            idx = rows[path.stem]
            if idx in seen:
                raise ValueError(f"Duplicate image for node {path.stem}")
            try:
                with Image.open(io.BytesIO(stream.extractfile(member).read())) as source:
                    rgb = source.convert("RGB")
            except (OSError, UnidentifiedImageError):
                continue
            seen.add(idx)
            indices.append(idx)
            images.append(rgb)
            if len(images) == batch_size:
                flush()
    if images:
        flush()
    if not seen:
        raise ValueError("No image filenames matched the MAGB node IDs")
    return text, image


def lora_features(texts, labels, base, classes, init, seed, cfg, device):
    """Fit one supervised text adapter and export its embedding and head output per node."""
    from peft import EvaConfig, LoraConfig, get_peft_model, initialize_lora_eva_weights
    from transformers import AutoModelForSequenceClassification, AutoTokenizer
    from torch.utils.data import DataLoader

    torch.manual_seed(seed)
    name, revision = cfg["backbone"], cfg["revision"]
    tok = pretrained(AutoTokenizer, name, revision)
    model = pretrained(AutoModelForSequenceClassification, name, revision, num_labels=classes)
    model = get_peft_model(model, LoraConfig(task_type="SEQ_CLS", r=cfg["rank"],
                           lora_alpha=2 * cfg["rank"], target_modules=["query", "value"],
                           eva_config=EvaConfig(rho=1.0) if init == "eva" else None,
                           init_lora_weights=init)).to(device)

    def batch(rows):
        return dict(tok([texts[i] for i in rows], return_tensors="pt", padding=True,
                        truncation=True, max_length=cfg["max_length"]).to(device))

    loader = DataLoader(base.tolist(), batch_size=cfg["batch_size"], shuffle=True)
    if init == "eva":
        eva_loader = DataLoader(base.tolist(), batch_size=cfg["batch_size"], collate_fn=batch)
        initialize_lora_eva_weights(model, dataloader=eva_loader)
    opt = torch.optim.AdamW(model.parameters(), lr=cfg["lr"])
    model.train()
    for _ in range(cfg["epochs"]):
        for ids in loader:
            opt.zero_grad()
            model(**batch(ids), labels=labels[ids].to(device)).loss.backward()
            opt.step()
    model.eval()
    vectors, logits = [], []
    with torch.inference_mode():
        for ids in DataLoader(range(len(texts)), batch_size=cfg["batch_size"]):
            output = model(**batch(ids), output_hidden_states=True)
            vectors.append(output.hidden_states[-1][:, 0].cpu())
            logits.append(output.logits.cpu())
    return {"embeddings": torch.cat(vectors), "logits": torch.cat(logits)}
