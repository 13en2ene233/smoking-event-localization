# 模型 / Models

## 权重与说明

| 文件 | 来源和用途 |
| --- | --- |
| `sequence.npz` | 本地训练的投影层、GRU、输出层、中心化参数及阈值0.80，默认时序推理 |
| `ridge45.npz` | 本地拟合岭回归，包含512维系数、截距及阈值0.50 |
| `scratch.pt`、`scratch.onnx` | 从随机初始化训练的四层CNN及等价ONNX导出，阈值0.15 |
| `smoking_cnn.pt` | 公开 ImageNet 初始化后的 MobileNetV3-Small 历史适配对照模型，阈值0.30 |
| `vision_model_quantized.onnx`（随课程ZIP；上游下载） | 冻结的 CLIP ViT-B/32 图像编码器，未在本项目重新训练；[Xenova](https://huggingface.co/Xenova/clip-vit-base-patch32)，MIT许可见 `CLIP-LICENSE.txt`，SHA256 `583fd1110a514667812fee7d684952aaf82a99b959760c8d7dca7e0ab9839299` |
| `sequence_training.json`、`benchmark.json`、`scratch_metrics.json` 等 | 训练曲线、折外选参、消融和完整逐片实验结果 |

## 运行环境

Windows 11 64 位、Python 3.13.0、Intel Core i9-14900HX，CPU 推理；NumPy 2.2.6、OpenCV 4.12.0.88、ONNX Runtime 1.32.0、Flask 3.1.2；训练使用 PyTorch 2.9.1+cpu 与 TorchVision 0.24.1+cpu，具体依赖 `requirements.txt`。仅运行网页时安装 `runtime.txt` 即可。环境不需要 GPU。全部本地训练模型权重均在此目录。冻结视觉编码器为第三方MIT预训练模型，完整89,117,001字节文件随课程ZIP提供；GitHub网页附件大小有限，仓库提供官方下载地址、校验值和下载脚本，不重新训练该编码器。

1. 取得课程提交ZIP并解压，进入包含 `smoking_review/` 与 `启动吸烟识别.cmd` 的源码根目录。下载本仓库 models 目录（如需要获取冻结编码器，运行 `python download_encoder.py`，或直接使用课程ZIP内完整ONNX），按文件名放入 `smoking_review/artifacts/`（已在ZIP中附带的同名模型可比对哈希）。不改变已有训练参数。
2. 创建虚拟环境并安装运行依赖：`py -3.13 -m venv .venv`，` .\.venv\Scripts\python.exe -m pip install -r smoking_review/runtime.txt`。
3. 执行 ` .\.venv\Scripts\python.exe -X utf8 -m smoking_review.app` 后浏览器访问 http://127.0.0.1:5066/ 。也可双击启动脚本；示例与测试见提交ZIP。
4. 若希望完整复现训练，安装 `smoking_review/requirements.txt`，下载 datasets 中清单所列原素材并置于规定路径，将 `image_audit.csv` 放入 `artifacts/`，运行 `python -X utf8 -m smoking_review.verify_data`、`python -X utf8 -m smoking_review.train_sequence`、`python -X utf8 -m smoking_review.benchmark`。独立CNN：`python -X utf8 -m smoking_review.train --epochs 18 --seed 1210 --output .runtime/freshcnn`，按提交ZIP README 的步骤导出 ONNX。复现请在副本执行，会覆盖副本的模型和指标；结果可能受运行平台影响。

## 校验与引用

`SHA256SUMS.txt` 列出模型及实验记录哈希；注意在本地加载受信任来源的权重。本地训练权重对应原期末报告，不把第三方预训练模型宣称为自研。CLIP 引用 Radford et al., Learning Transferable Visual Models From Natural Language Supervision, ICML 2021；模型转换来源 Xenova/Hugging Face，MIT许可文件随包。数据引用及来源见 `../datasets/README.md`。
