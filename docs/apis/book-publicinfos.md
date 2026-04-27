# book-publicinfos

批量获取公开图书信息。

## 请求

- Method: `POST`
- URL: `https://weread.qq.com/web/book/publicinfos`

请求参数/请求体：

```json
{"bookIds":["bookId"]}
```

## 测试

```powershell
python tests/weread_api_test.py book-publicinfos --book-id 3300008485
```

## 返回数据

返回微信读书原始 JSON；`chapter-content` 会返回解密后的 `html`、`style` 和 `format`。
