import cv2
import matplotlib.pyplot as plt

# 想看哪张图就改这里
idx = "00002"

# 原图
rgb = cv2.imread(f"../data/USOD10k/TE/RGB/{idx}.png")
rgb = cv2.cvtColor(rgb, cv2.COLOR_BGR2RGB)

# GT
gt = cv2.imread(f"../data/USOD10k/TE/GT/{idx}.png", 0)

# 预测结果
pred = cv2.imread(f"preds/USOD10K/{idx}.png", 0)

plt.figure(figsize=(12,4))

plt.subplot(1,3,1)
plt.title("RGB")
plt.imshow(rgb)
plt.axis("off")

plt.subplot(1,3,2)
plt.title("GT")
plt.imshow(gt, cmap="gray")
plt.axis("off")

plt.subplot(1,3,3)
plt.title("Prediction")
plt.imshow(pred, cmap="gray")
plt.axis("off")

plt.tight_layout()
plt.savefig("compare.png", dpi=300)
plt.show()

print("保存成功：compare.png")