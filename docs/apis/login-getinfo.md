# login-getinfo

查询扫码登录信息。

## 请求

- Method: `POST`
- URL: `https://weread.qq.com/web/login/getinfo`

请求参数/请求体：

```json
{"uid":"登录 uid"}
```

## 测试

```powershell
python tests/weread_api_test.py login-getinfo --uid <uid>
```

## 返回数据

返回微信读书原始 JSON；`chapter-content` 会返回解密后的 `html`、`style` 和 `format`。
