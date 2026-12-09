# TouchDesigner 波形播放器控制器

为**现有 Audio File In CHOP**提供简洁的播放界面：播放/暂停、整曲波形、拖动定位、当前时间与总时长。

![界面预览](preview.png)

## 使用

1. 下载并将 `Waveform_Controller.tox` 拖入工程。
2. 在组件 **Player** 参数页，将已有的 Audio File In CHOP 拖入 **Source**。
3. 将音频节点的 Play Mode 设为 **Sequential**，保留原有音频输出连接。
4. 右键组件 → **View** 打开界面。

点击播放图标控制播放/暂停。点击或拖动波形，松手后跳转；原本暂停则保持暂停，原本播放则继续播放。已播放部分显示青色。

## 参数

| 参数 | 用途 |
| --- | --- |
| Source | 需要控制的 Audio File In CHOP |
| Refresh Waveform | 同路径文件被替换后，手动重新分析波形 |
| Status | 只读状态与错误提示 |

## 注意

- 测试环境：TouchDesigner **2025.33230 / Windows**。其他版本和平台尚未验证。
- 全部自定义代码内嵌在 `.tox` 中，无需额外携带代码文件夹。
- 控制器不输出声音；声音仍由原工程的 Audio Device Out CHOP 播放。
- 镜头若读取同一音乐节点的进度，会随跳转同步变化；粒子反馈、节拍计数等状态不会自动倒带。
- 波形只在选择来源、更换文件或手动刷新时分析，进度着色由 GPU 完成。
- 整首音频解码后会占用内存，长文件首次分析可能稍有停顿。
- 已验证本地 PCM WAV；其他格式取决于 TouchDesigner 解码支持，不面向网络音频流。
- 这是松手后定位，不是拖动时持续发声的搓碟工具。
- 建议面板宽度至少 360 像素，默认 720 × 80。

可编辑脚本见 [src](src)，修改步骤见 [DEVELOPMENT.md](DEVELOPMENT.md)。发行包不包含音乐和原视听工程。

自定义代码和组件修改采用 [MIT](LICENSE) 许可证。TouchDesigner 及其内置组件仍遵循各自许可证。本项目并非 Derivative 官方产品。
