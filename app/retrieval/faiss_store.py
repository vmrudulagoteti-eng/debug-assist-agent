import os, json, faiss, numpy as np
from app.config import FAISS_INDEX_PATH, FAISS_META_PATH, EMBED_DIM, LOG

class FaissStore:
    def __init__(self, index_path=FAISS_INDEX_PATH, meta_path=FAISS_META_PATH, dim=EMBED_DIM):
        self.index_path = index_path
        self.meta_path = meta_path
        self.dim = dim
        self.index = None
        self.next_id = 0
        self.id_to_fp = {}
        self.fp_to_example = {}
        self._load()

    def _load(self):
        if os.path.exists(self.index_path) and os.path.exists(self.meta_path):
            try:
                self.index = faiss.read_index(self.index_path)
                with open(self.meta_path, "r", encoding="utf-8") as f:
                    meta = json.load(f)
                self.id_to_fp = meta.get("id_to_fp", {})
                self.fp_to_example = meta.get("fp_to_example", {})
                self.next_id = meta.get("next_id", 0)
                LOG.info("Loaded FAISS index with %d vectors", self.next_id)
            except Exception as e:
                LOG.warning("Failed to load FAISS: %s", e)

    def _save_meta(self):
        meta = {
            "id_to_fp": self.id_to_fp,
            "fp_to_example": self.fp_to_example,
            "next_id": self.next_id,
            "dim": self.dim
        }
        with open(self.meta_path, "w", encoding="utf-8") as f:
            json.dump(meta, f, indent=2)

    def ensure_index(self):
        if self.index is None:
            self.index = faiss.IndexFlatIP(self.dim)
            self._save_meta()

    def add(self, fp, vec, example):
        self.ensure_index()
        if fp in self.fp_to_example:
            return
        arr = vec.reshape(1, -1).astype("float32")
        faiss.normalize_L2(arr)
        self.index.add(arr)
        self.id_to_fp[str(self.next_id)] = fp
        self.fp_to_example[fp] = example
        self.next_id += 1
        faiss.write_index(self.index, self.index_path)
        self._save_meta()

    def search(self, vec, k):
        if self.index is None:
            return [], []
        arr = vec.reshape(1, -1).astype("float32")
        faiss.normalize_L2(arr)
        D, I = self.index.search(arr, k)
        dists = [float(x) for x in D[0].tolist()]
        fps = [None if idx == -1 else self.id_to_fp.get(str(int(idx))) for idx in I[0].tolist()]
        return dists, fps
