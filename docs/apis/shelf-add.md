# shelf-add

添加书籍到书架。

## 请求

- Method: `POST`
- URL: `https://weread.qq.com/web/shelf/add`

请求参数/请求体：

```json
{"bookIds":["bookId"]}
```

## 测试

```powershell
python tests/weread_api_test.py shelf-add --book-id 3300008485 --execute
```

## 返回数据

返回微信读书原始 JSON；`chapter-content` 会返回解密后的 `html`、`style` 和 `format`。

写入类接口默认 dry-run，加 `--execute` 才会真实提交。
