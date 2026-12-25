# 数据集 / Datasets

## 本仓库提供的实际数据

- `image_features.npz`：实际审计通过的 1,111 张图像的 512 维 L2 归一化 CLIP 特征。`features` 为 (1111, 512)，`labels` 为类别（0=非吸烟，1=吸烟），`paths`、`splits`、`groups` 分别对应原图相对路径、划分、来源组。训练 777，验证 167，测试 167。原副本 1120 张，审计排除项仍可在 `image_audit.csv` 追溯。
- `video_features.npz`：91 段视频逐帧提取的 1,477 个特征（每秒约4个）。`features` 数组按视频拼接，`times` 为时间戳秒，`labels` 是中心时刻是否落入人工标注吸烟区间（0/1），`offsets` 是每个视频在数组中的起止下标，元数据见 `video_features_metadata.json`。第 i 段对应 `[offsets[i]:offsets[i+1]]`。开发 45 段（766 帧），独立测试 46 段（首批20、追加16、固定模型后新增10）。窗口不可跨视频。
- `video_annotations.csv`、`video_more.csv` 是开发标签；`video_holdout.csv`、`video_extra.csv`、`video_fresh.csv` 为测试标签。`video_files.csv` 列出项目91段原视频的下载地址与 SHA256。`image_review.csv` 为人工审计决策，`image_audit.csv` 为图片路径、哈希、分组、划分与审计记录。
- `dataset_summary.json` 核对数量与编码器指纹，`SHA256SUMS.txt` 校验本目录文件。所有 NPZ 均为数值、字符串数组，可用 `np.load(..., allow_pickle=False)`。

重新提取特征时，本地程序审计了图片 SHA256、跨分区重复及视频来源重叠。图像训练集 777 张形成重复五帧窗口，开发视频 766 帧形成真实五帧窗口；共 1543 条训练样本。公开特征为固定编码器输入，未对模型重训，测试样本不用作调参。

## 原始素材来源与复现

1. Ali Khan, *Smoker Detection Dataset*, 2022，DOI `10.17632/j45dj8bgfc.1`。原始发布页：https://data.mendeley.com/datasets/j45dj8bgfc/1 （CC BY 4.0）。课程项目实际使用明确引用原始数据集的 Kaggle 副本：https://www.kaggle.com/datasets/sujaykapadnis/smoking 。副本ZIP SHA256 `4236a132b0350eec8a7418c8693be0d0246425c9f2c8315ccd83aa1c659adee8`，两份公开副本逐图相同，但未与原档案逐图比对。获取后放到项目 `smoking_review/data/ali-khan-2022/`，保持内部路径。引用：A. Khan et al., CNN-Based Smoker Classification and Detection in Smart City Application, Sensors 22(3), 892, 2022。
2. HMDB51，原始发布页：https://serre.lab.brown.edu/hmdb51.html （站点标注 CC BY 4.0）；课程使用的镜像：https://huggingface.co/datasets/Sina272/hmdb51-v2/tree/main/videos 。按 `video_files.csv` 的相对路径下载对应视频至项目 `smoking_review/data/hmdb51/`，逐文件 SHA256 验证。引用：H. Kuehne, H. Jhuang, E. Garrote, T. Poggio and T. Serre, HMDB: A large video database for human motion recognition, ICCV 2011。
3. 原始素材权利以源站及内容本身权利为准。虽然原发布页标注 CC BY 4.0，原始图片及影视片段可能涉及人物、摄影和影视著作权。这里仅提供实际衍生的数值特征、标签、划分、源地址和校验信息，不再公开原始图片/视频。使用时请保留来源和引用，不用于身份识别。

## 快速读取

```python
import numpy as np
with np.load('image_features.npz', allow_pickle=False) as a:
    print(a['features'].shape, a['labels'].shape, a['splits'])
with np.load('video_features.npz', allow_pickle=False) as v:
    i = 0
    lo, hi = v['offsets'][i:i+2]
    print(v['features'][lo:hi].shape, v['times'][lo:hi], v['labels'][lo:hi])
```
