[English](./README.md) · **繁體中文** · [Français](./README-fr.md)

# 翁逸宏 Yi-Hung Wong

**機器學習工程師 · 聯發科技 · 台灣新竹**

我做電腦視覺，把攝影機拍到的畫面轉成現場人員可以處理的警示。我也開發 Word 文件自動化工具和 Telegram 聊天機器人，讓人能在熟悉的軟體裡使用 AI。

## 工地危害偵測

辨識安全帽，是找出畫面裡的物件。判斷工人是否太靠近高空作業車，還得看兩者的相對位置。這個專案把 YOLO 偵測結果和距離、工區邊界等規則結合，讓現場人員收到警示後，能回看觸發警示的畫面。

| 人員過於接近機具 | 人員進入管制區 |
| :--- | :--- |
| ![高空作業車旁的工人被標記為距離過近](https://raw.githubusercontent.com/yihong1120/Construction-Hazard-Detection/6d47683116ea2548c6f65b5ba43c6c219536df9c/assets/images/demo/person_near_machinery.jpg) | ![系統標出進入交通錐圍設區域的人員](https://raw.githubusercontent.com/yihong1120/Construction-Hazard-Detection/6d47683116ea2548c6f65b5ba43c6c219536df9c/assets/images/demo/persons_in_restricted_zones.jpg) |

[查看專案與架構](https://github.com/yihong1120/Construction-Hazard-Detection/blob/HEAD/README-zh-tw.md) · [瀏覽偵測模型](https://huggingface.co/yihong1120/Construction-Hazard-Detection)

## 其他作品

- **[Word Automation MCP](https://github.com/yihong1120/Word-Automation-MCP)** 讓 AI 助理透過 Windows 上的 Word 桌面程式編輯文件。
- **[VisionSnap](https://github.com/yihong1120/VisionSnap)** 將 iPhone 拍到的影像送到 Google Cloud 上的 YOLOv8 模型，再把辨識結果顯示在手機上。
- **[Llama2 Telegram Bot](https://github.com/yihong1120/Llama2-Telegram-Bot)** 把 Llama 2 接進 Telegram，讓使用者直接在聊天室裡和模型對話。

---

[電子郵件](mailto:qazsx748596@gmail.com) · [LinkedIn](https://www.linkedin.com/in/yi-hung-wong-7b7859a1/) · [Instagram](https://www.instagram.com/yihong1120/) · [Facebook](https://fb.com/翁逸宏)
