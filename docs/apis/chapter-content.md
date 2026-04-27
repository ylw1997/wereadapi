# chapter-content

获取并解密章节内容。

## 请求

- Method: `POST`
- URL: `https://weread.qq.com/web/book/chapter/e_* 或 /web/book/chapter/t_*`

请求参数/请求体：

```json
带 b、c、r、st、ct、ps、pc、s 签名字段
```

## 测试

```powershell
python tests/weread_api_test.py chapter-content --book-id 3300008485 --chapter-uid 1
```

## 返回数据

返回微信读书原始 JSON；`chapter-content` 会返回解密后的 `html`、`style` 和 `format`。
