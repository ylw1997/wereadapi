# login-getuid

获取扫码登录 uid。

## 请求

- Method: `POST`
- URL: `https://weread.qq.com/web/login/getuid`

请求参数/请求体：

```json
{}
```

## 测试

```powershell
python tests/weread_api_test.py login-getuid
```

## 返回数据

返回微信读书原始 JSON；`chapter-content` 会返回解密后的 `html`、`style` 和 `format`。
