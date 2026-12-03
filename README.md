# GPT 小姐 · Q 版白龙娘
GPT 小姐的 Q 版半身动画形象。保留网站原设的银白发、紫瞳和龙角；待机偶尔眨眼，打招呼时才挥手。

![Q 版半身动作预览](preview.gif)

| 文件 | 内容 |
| --- | --- |
| `sprite-sheet.png` | ChatGPT Pet v2 动作图集，透明 PNG，1536 × 2288 像素 |
| `preview.gif` | 从图集导出的动作预览 |
| `motion-reference-48fps.mp4` | Gemini 半身动作参考，静音 10 秒，由 24 fps 补帧至 48 fps；不是可直接导入的头像 |
| `source-frames.zip` | 整理后的源帧 PNG，供查阅和后续修改 |
| `ATTRIBUTION.txt` | 原作、Q 版参考及授权信息 |

图集为 8 列 × 11 行，单格 192 × 208 像素。前 9 行依次是待机、向右移动、向左移动、挥手、跳跃、失败、等待、处理中、检查；最后 2 行是 16 个朝向。头像实际帧数由各动作槽限制，和视频帧率不同。

## 素材与授权
- 原角色： [ZipZipPipe](https://www.bilibili.com/opus/1238613841710940181)
- Q 版造型参考： [CrossPet / lokicorvus](https://genderswapai.com/ai-gijinka/gpt/desktop-pet)
- 本项目修改：半身构图、动作生成与整理、透明图集、视频补帧。美术与其演绎素材按 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) 整理，非商业使用，保留署名，演绎作品以相同方式共享。

## 下载与使用

- 只想看效果：打开 [GIF 预览](preview.gif) 或 [48 fps 视频](motion-reference-48fps.mp4)。
- 要用作自定义小人：下载 [sprite-sheet.png](sprite-sheet.png)，在支持 ChatGPT Pet v2 的自定义小人入口中使用原尺寸透明 PNG；不要上传 GIF 或 MP4。
- 要改动作：解压 [源帧包](source-frames.zip)，在原有格子里替换动作。发布前运行下方校验，再用实际头像大小检查眨眼、挥手与循环接缝。PNG 图集规则见 [格式说明](SPRITE-FORMAT.md)。

## 校验图集

需要 Python 3 和 Pillow。从仓库根目录运行：

```sh
python -m pip install Pillow
python validate_sprite.py sprite-sheet.png
```

会检查文件大小、格式、尺寸、透明通道和每行动作帧的分布。动作是否自然仍需看预览，脚本不能替代肉眼检查。
