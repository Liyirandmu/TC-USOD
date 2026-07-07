# TC-USOD

> **Reproduction of TC-USOD: Turbidity-Similarity Decoupling for Underwater Salient Object Detection**

---

## 📄 Paper

**Title**

Turbidity-Similarity Decoupling: Feature-Consistent Mutual Learning for Underwater Salient Object Detection

This repository is my personal reproduction of the TC-USOD paper for academic study and research purposes.

---

## 🎯 Dataset

The experiments are conducted on the **USOD10K** benchmark.

> **Note:**  
> The dataset is **not included** in this repository.

---

## 📁 Project Structure

```
TC-USOD
│
├── Evaluation/          # Evaluation scripts
├── Models/              # Model implementation
├── network/             # Network architecture
├── pytorch_iou/         # IoU Loss
├── pytorch_ssim/        # SSIM Loss
│
├── Training.py
├── Testing.py
├── train_test_eval.py
├── dataset.py
├── transforms.py
├── vis.py
├── run.sh
│
├── README.md
└── .gitignore
```

---

## 💻 Environment

- Ubuntu
- Python 3.10
- PyTorch
- CUDA
- OpenCV
- timm

---

## 🚀 Reproduction Results

The reproduced performance on **USOD10K** is shown below.

| Metric | Result |
|---------|---------|
| MAE | **0.0201** |
| max-Fm | **0.9236** |
| mean-Fm | **0.9098** |
| max-Emeasure | **0.9683** |
| mean-Emeasure | **0.9634** |
| S-measure | **0.9215** |
| AP | **0.9170** |
| AUC | **0.9692** |

The reproduced results are close to those reported in the original paper.

---

## ▶️ Testing

Run the following command for evaluation.

```bash
python train_test_eval.py
```

Please modify the dataset path and pretrained model path according to your local environment before running.

---

## 📌 Notes

- This repository only contains the source code.
- Dataset is not included.
- Pretrained weights are not included.
- Prediction results are not included.
- Please prepare the dataset and pretrained models separately.

---

## 📚 Acknowledgements

This project is based on the original implementation of **TC-USOD**.

Thanks to the authors for making their work publicly available.

---

## 👤 Author

**Yiran Li**

Graduate Student

**Research Interests**

- Underwater Salient Object Detection (USOD)
- Computer Vision

---

## ⚠️ Disclaimer

This repository is intended for **academic research and paper reproduction only**.

If you use the original method in your research, please cite the original paper.
