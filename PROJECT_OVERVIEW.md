# instagrapi 项目概览

> 快速理解用 · 非技术版解说

---

## 一句话总结

**instagrapi 是一个用 Python 操控 Instagram 的工具库。**
可以用代码自动执行「登录、发帖、下载、发私信、获取数据」等本来需要手动操作的事情。

---

## 这个库能做什么？

| 功能分类 | 具体能做的事 |
|---------|------------|
| 账号管理 | 登录、保存登录状态、切换多账号、双重认证 |
| 内容获取 | 获取用户帖子、Reels、Story、IGTV |
| 内容下载 | 下载图片、视频、相册 |
| 内容发布 | 上传图片、视频、Reels、Story |
| 社交互动 | 点赞、评论、关注、发私信（DM） |
| 数据查询 | 查粉丝列表、搜索用户、搜索位置、搜索话题标签 |
| 数据洞察 | 获取帖子数据（Insights） |
| 笔记功能 | 创建/删除 Notes（Instagram 笔记） |

---

## 项目文件结构

```
instagrapi/
├── instagrapi/           ← 核心代码
│   ├── __init__.py       ← 入口（Client 类在这里）
│   ├── types.py          ← 数据结构定义（用户、帖子、Story 等）
│   ├── mixins/           ← 各功能模块（每个文件对应一种功能）
│   │   ├── auth.py       　← 登录认证
│   │   ├── user.py       　← 用户相关
│   │   ├── media.py      　← 帖子/内容相关
│   │   ├── direct.py     　← 私信（DM）
│   │   ├── story.py      　← Story
│   │   ├── comment.py    　← 评论
│   │   ├── hashtag.py    　← 话题标签
│   │   ├── location.py   　← 地点
│   │   ├── insights.py   　← 数据洞察
│   │   └── ...（共30+个模块）
│   └── extractors.py     ← 解析 Instagram 返回数据
├── examples/             ← 使用示例代码（可直接参考运行）
│   ├── session_login.py  　← 登录示例
│   ├── download_user_media.py ← 下载用户内容示例
│   ├── upload_media.py   　← 上传内容示例
│   ├── direct_message.py 　← 发私信示例
│   └── bot.py            　← 机器人示例
├── docs/                 ← 文档
└── tests/                ← 测试代码
```

---

## 最基本的使用方式（代码示例）

### 登录
```python
from instagrapi import Client

cl = Client()
cl.login("账号", "密码")
```

### 获取用户帖子
```python
user_id = cl.user_id_from_username("目标用户名")
posts = cl.user_medias(user_id, amount=10)  # 获取最近10条
```

### 保存登录状态（下次不用重新登录）
```python
cl.dump_settings("session.json")  # 保存

# 下次使用时：
cl.load_settings("session.json")
cl.login("账号", "密码")
```

---

## 技术规格

| 项目 | 内容 |
|-----|------|
| 语言 | Python 3.10 以上 |
| 安装方式 | `pip install instagrapi` |
| API 类型 | 非官方（逆向工程 Instagram 的移动端 + Web API） |
| 维护状态 | 积极维护中（最新版 2.7.1） |
| 许可证 | MIT |

---

## 使用时需要注意的事项

> ⚠️ 这是**非官方**工具，使用时有以下风险：

1. **账号封禁风险** — Instagram 可能检测到自动化操作并封号
2. **API 随时可能变更** — Instagram 更新后库可能暂时失效
3. **不适合大规模生产环境** — 适合测试、研究、小规模内部自动化
4. **需要代理** — 大量操作时建议配合代理服务器使用

---

## 适合用来做什么？

- 自动下载自己账号的历史内容备份
- 批量获取竞品账号的帖子数据用于分析
- 自动发送私信通知（小规模）
- 监控特定话题标签的新帖子
- 内部工具自动化（定期发布内容等）

---

## 相关资源

- 官方文档：https://subzeroid.github.io/instagrapi/
- GitHub：https://github.com/subzeroid/instagrapi
- 异步版本（aiograpi）：https://github.com/subzeroid/aiograpi
- 托管服务（无需自建）：https://hikerapi.com/
