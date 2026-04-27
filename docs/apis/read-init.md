# read-init

开始阅读并获取 readerToken。

## 请求

- Method: `POST`
- URL: `https://weread.qq.com/web/book/read`

请求参数/请求体：

```json
带 appId、b、c、pc、ps、s 等签名字段
```

## 测试

```powershell
python tests/weread_api_test.py read-init --book-id 3300008485 --chapter-uid 1
```

## 返回数据

返回微信读书原始 JSON；`chapter-content` 会返回解密后的 `html`、`style` 和 `format`。

写入类接口默认 dry-run，加 `--execute` 才会真实提交。
