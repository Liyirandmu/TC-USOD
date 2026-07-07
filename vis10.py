import os
import cv2
import matplotlib.pyplot as plt

ids = ["00002", "00012", "00022", "00032", "00042",
       "00052", "00062", "00072", "00082", "00092"]

plt.figure(figsize=(12, 30))

for i, idx in enumerate(ids):
    rgb_path = f"../data/USOD10k/TE/RGB/{idx}.png"
    gt_path = f"../data/USOD10k/TE/GT/{idx}.png"
    pred_path = f"preds/USOD10K/{idx}.png"

    rgb = cv2.cvtColor(cv2.imread(rgb_path), cv2.COLOR_BGR2RGB)
    gt = cv2.imread(gt_path, 0)
    pred = cv2.imread(pred_path, 0)

    for j, (img, title, cmap) in enumerate([
        (rgb, f"{idx} RGB", None),
        (gt, "GT", "gray"),
        (pred, "Pred", "gray")
    ]):
        plt.subplot(len(ids), 3, i * 3 + j + 1)
        plt.imshow(img, cmap=cmap)
        plt.title(title)
        plt.axis("off")

plt.tight_layout()
plt.savefig("compare10.png", dpi=200)
print("保存成功：compare10.png")