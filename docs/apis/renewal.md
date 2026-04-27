# renewal

Cookie 续期。

## 请求

- Method: `POST`
- URL: `https://weread.qq.com/web/login/renewal`

请求参数/请求体：

```json
{"rq":"encoded url"}
```

## 测试

```powershell
python tests/weread_api_test.py renewal
```

## 返回数据

返回微信读书原始 JSON；`chapter-content` 会返回解密后的 `html`、`style` 和 `format`。
