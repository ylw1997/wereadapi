# review-list

获取书评列表。

## 请求

- Method: `GET`
- URL: `https://weread.qq.com/web/review/list`

请求参数/请求体：

```json
query: bookId/listType/maxIdx/count/listMode/synckey
```

## 测试

```powershell
python tests/weread_api_test.py review-list --book-id 3300008485
```

## 返回数据

返回微信读书原始 JSON；`chapter-content` 会返回解密后的 `html`、`style` 和 `format`。
