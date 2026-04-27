# confirm-url

生成扫码确认链接。

## 请求

- Method: `LOCAL`
- URL: `https://weread.qq.com/web/confirm?pf=2&uid={uid}`

请求参数/请求体：

```json
{"uid":"登录 uid"}
```

## 测试

```powershell
python tests/weread_api_test.py confirm-url --uid <uid>
```

## 返回数据

返回微信读书原始 JSON；`chapter-content` 会返回解密后的 `html`、`style` 和 `format`。
