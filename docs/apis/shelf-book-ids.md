# shelf-book-ids

查询书籍是否在书架。

## 请求

- Method: `GET`
- URL: `https://weread.qq.com/web/shelf/bookIds`

请求参数/请求体：

```json
query: bookIds=逗号分隔
```

## 测试

```powershell
python tests/weread_api_test.py shelf-book-ids --book-id 3300008485
```

## 返回数据

返回微信读书原始 JSON；`chapter-content` 会返回解密后的 `html`、`style` 和 `format`。
