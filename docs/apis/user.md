# user

查询用户信息。

## 请求

- Method: `GET`
- URL: `https://weread.qq.com/web/user`

请求参数/请求体：

```json
query: userVid
```

## 测试

```powershell
python tests/weread_api_test.py user --vid <vid>
```

## 返回数据

返回微信读书原始 JSON；`chapter-content` 会返回解密后的 `html`、`style` 和 `format`。
