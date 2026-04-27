# bookmark-list

获取书签列表。

## 请求

- Method: `GET`
- URL: `https://weread.qq.com/web/book/bookmarklist`

请求参数/请求体：

```json
query: bookId
```

## 测试

```powershell
python tests/weread_api_test.py bookmark-list --book-id 3300008485
```

## 返回数据

返回微信读书原始 JSON；`chapter-content` 会返回解密后的 `html`、`style` 和 `format`。
