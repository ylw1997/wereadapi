# review-add

新增书评。

## 请求

- Method: `POST`
- URL: `https://weread.qq.com/web/review/add`

请求参数/请求体：

```json
{"bookId":"","content":"","newRatingLevel":1,"type":4}
```

## 测试

```powershell
python tests/weread_api_test.py review-add --book-id 3300008485 --content "不错" --execute
```

## 返回数据

返回微信读书原始 JSON；`chapter-content` 会返回解密后的 `html`、`style` 和 `format`。

写入类接口默认 dry-run，加 `--execute` 才会真实提交。
