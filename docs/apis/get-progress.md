# get-progress

获取阅读进度。

## 请求

- Method: `GET`
- URL: `https://weread.qq.com/web/book/getProgress`

请求参数/请求体：

```json
query: bookId
```

## 测试

```powershell
python tests/weread_api_test.py get-progress --book-id 3300008485
```

## 返回数据

返回微信读书原始 JSON；`chapter-content` 会返回解密后的 `html`、`style` 和 `format`。
