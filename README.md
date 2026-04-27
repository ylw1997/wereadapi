# wereadapi

微信读书 API 文档和测试仓库。

这个仓库整理当前使用的微信读书接口，包含：

- `docs/apis/*.md`: 每个 API 一份 Markdown 文档
- `tests/weread_api_test.py`: Python 测试客户端
- `.github/workflows/check.yml`: 基础语法校验
- `.env.example`: 环境变量示例

## 当前支持接口

- [login-getuid 获取扫码登录 uid](docs/apis/login-getuid.md)
- [confirm-url 生成扫码确认链接](docs/apis/confirm-url.md)
- [login-getinfo 查询扫码登录信息](docs/apis/login-getinfo.md)
- [weblogin Web 登录](docs/apis/weblogin.md)
- [session-init 初始化会话](docs/apis/session-init.md)
- [renewal Cookie 续期](docs/apis/renewal.md)
- [login-notify 登录通知](docs/apis/login-notify.md)
- [shelf-sync 同步书架](docs/apis/shelf-sync.md)
- [shelf-sync-book 获取迷你书架数据](docs/apis/shelf-sync-book.md)
- [shelf-book-ids 查询书籍是否在书架](docs/apis/shelf-book-ids.md)
- [shelf-add 添加到书架](docs/apis/shelf-add.md)
- [book-info 图书详情](docs/apis/book-info.md)
- [book-publicinfos 批量公开图书信息](docs/apis/book-publicinfos.md)
- [book-search 图书搜索页数据](docs/apis/book-search.md)
- [chapter-infos 章节目录](docs/apis/chapter-infos.md)
- [get-progress 阅读进度](docs/apis/get-progress.md)
- [read-init 开始阅读](docs/apis/read-init.md)
- [read 上报阅读进度](docs/apis/read.md)
- [bookmark-list 书签列表](docs/apis/bookmark-list.md)
- [chapter-content 章节内容解密](docs/apis/chapter-content.md)
- [underlines 章节划线](docs/apis/underlines.md)
- [read-reviews 章节热门想法](docs/apis/read-reviews.md)
- [user 用户信息](docs/apis/user.md)
- [categories 分类列表](docs/apis/categories.md)
- [category-info 分类详情](docs/apis/category-info.md)
- [category-books 分类图书](docs/apis/category-books.md)
- [recommend-books 推荐书籍](docs/apis/recommend-books.md)
- [balance 账户余额](docs/apis/balance.md)
- [member-card-summary 会员卡信息](docs/apis/member-card-summary.md)
- [review-list 书评列表](docs/apis/review-list.md)
- [review-single 书评详情](docs/apis/review-single.md)
- [review-add 新增书评](docs/apis/review-add.md)

## 凭据

不要把 Cookie 写进仓库。测试脚本从环境变量读取：

```powershell
$env:WEREAD_COOKIE="你的微信读书 Cookie"
```

## 安装

```powershell
cd APIS/wereadapi
python -m pip install -r requirements.txt
```

## 测试

```powershell
python tests/weread_api_test.py login-getuid
python tests/weread_api_test.py categories
python tests/weread_api_test.py shelf-sync
python tests/weread_api_test.py book-info --book-id 3300008485
```

写入类接口默认 dry-run，必须显式加 `--execute` 才会真实调用：

```powershell
python tests/weread_api_test.py shelf-add --book-id 3300008485 --execute
python tests/weread_api_test.py review-add --book-id 3300008485 --content "不错" --execute
```

## 文档索引

见 [docs/README.md](docs/README.md)。
