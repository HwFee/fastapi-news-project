# API 接口文档

## 概述

本文档详细描述了新闻系统的API接口，包括用户管理、新闻浏览、收藏和历史记录等功能模块。

## 基础URL

```
http://localhost:8000
```

## 认证方式

大部分接口需要认证，认证通过在请求头中添加 `Authorization` 字段实现。后端兼容两种格式：

```
Authorization: <token>
Authorization: Bearer <token>
```

> 推荐使用带 `Bearer` 前缀的标准 HTTP 写法。

## 响应格式

所有接口返回JSON格式数据，通用响应结构如下：

```json
{
  "code": 200,
  "message": "success",
  "data": {}
}
```

## 接口详情

### 用户管理模块

#### 1. 用户注册

- **接口地址**: `POST /api/user/register`
- **请求参数**:

| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| username | string | 是 | 用户名 |
| password | string | 是 | 密码 |

- **请求示例**:

```json
{
  "username": "example_user",
  "password": "example_password"
}
```

- **响应示例**:

```json
{
  "code": 200,
  "message": "注册成功",
  "data": {
    "token": "用户访问令牌",
    "userInfo": {
      "id": 1,
      "username": "example_user",
      "bio": "这个人很懒，什么都没留下",
      "avatar": "https://fastly.jsdelivr.net/npm/@vant/assets/cat.jpeg"
    }
  }
}
```

#### 2. 用户登录

- **接口地址**: `POST /api/user/login`
- **请求参数**:

| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| username | string | 是 | 用户名 |
| password | string | 是 | 密码 |

- **请求示例**:

```json
{
  "username": "example_user",
  "password": "example_password"
}
```

- **响应示例**:

```json
{
  "code": 200,
  "message": "登录成功",
  "data": {
    "token": "用户访问令牌",
    "userInfo": {
      "id": 1,
      "username": "example_user",
      "nickname": null,
      "avatar": "https://fastly.jsdelivr.net/npm/@vant/assets/cat.jpeg",
      "bio": "这个人很懒，什么都没留下"
    }
  }
}
```

#### 3. 获取用户信息

- **接口地址**: `GET /api/user/info`
- **请求头**: 需要认证
- **响应示例**:

```json
{
  "code": 200,
  "message": "success",
  "data": {
    "id": 1,
    "username": "example_user",
    "nickname": null,
    "avatar": "https://fastly.jsdelivr.net/npm/@vant/assets/cat.jpeg",
    "gender": "unknown",
    "bio": "这个人很懒，什么都没留下"
  }
}
```

#### 4. 更新用户信息

- **接口地址**: `PUT /api/user/update`
- **请求头**: 需要认证
- **请求参数**:

| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| nickname | string | 否 | 昵称 |
| avatar | string | 否 | 头像URL |
| gender | string | 否 | 性别 |
| bio | string | 否 | 个人简介 |
| phone | string | 否 | 手机号 |

- **请求示例**:

```json
{
  "bio": "这是我的个人简介"
}
```

- **响应示例**:

```json
{
  "code": 200,
  "message": "更新成功",
  "data": {
    "id": 1,
    "username": "example_user",
    "nickname": null,
    "avatar": "https://fastly.jsdelivr.net/npm/@vant/assets/cat.jpeg",
    "gender": "unknown",
    "bio": "这是我的个人简介"
  }
}
```

#### 5. 修改用户密码

- **接口地址**: `PUT /api/user/password`
- **请求头**: 需要认证
- **请求参数**:

| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| oldPassword | string | 是 | 当前密码 |
| newPassword | string | 是 | 新密码 |

- **请求示例**:

```json
{
  "oldPassword": "current_password",
  "newPassword": "new_password"
}
```

- **响应示例**:

```json
{
  "code": 200,
  "message": "密码修改成功",
  "data": null
}
```

### 新闻模块

#### 1. 获取新闻分类列表

- **接口地址**: `GET /api/news/categories`
- **请求参数**:

| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| skip | integer | 否 | 跳过的记录数，默认为0 |
| limit | integer | 否 | 返回的记录数限制，默认为100 |

- **请求示例**:

```
GET /api/news/categories
GET /api/news/categories?skip=0&limit=10
```

- **响应示例**:

```json
{
  "code": 200,
  "message": "success",
  "data": [
    {
      "id": 1,
      "created_at": "2023-01-01T00:00:00",
      "updated_at": "2023-01-01T00:00:00",
      "name": "科技",
      "sort_order": 0
    }
  ]
}
```

#### 2. 获取新闻列表

- **接口地址**: `GET /api/news/list`
- **请求参数**:

| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| categoryId | integer | 是 | 分类ID |
| page | integer | 否 | 页码，默认为1 |
| pageSize | integer | 否 | 每页显示的新闻数量，最大值为100，默认为10 |

- **请求示例**:

```
GET /api/news/list?categoryId=1
GET /api/news/list?categoryId=1&page=2&pageSize=20
```

- **响应示例**:

```json
{
  "code": 200,
  "message": "success",
  "data": {
    "list": [
      {
        "id": 1,
        "publish_time": "2023-01-01T00:00:00",
        "created_at": "2023-01-01T00:00:00",
        "updated_at": "2023-01-01T00:00:00",
        "category": null,
        "title": "新闻标题",
        "description": "新闻简介",
        "content": "新闻内容",
        "image": null,
        "author": null,
        "category_id": 1,
        "views": 0
      }
    ],
    "total": 100,
    "hasMore": true
  }
}
```

#### 3. 获取新闻详情

- **接口地址**: `GET /api/news/detail`
- **请求参数**:

| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| id | integer | 是 | 新闻ID |

- **请求示例**:

```
GET /api/news/detail?id=1
```

- **响应示例**:

```json
{
  "code": 200,
  "message": "success",
  "data": {
    "id": 1,
    "title": "新闻标题",
    "content": "新闻内容",
    "image": null,
    "author": null,
    "publishTime": "2023-01-01T00:00:00",
    "categoryId": 1,
    "views": 1,
    "relatedNews": []
  }
}
```

### 收藏模块

#### 1. 检查新闻收藏状态

- **接口地址**: `GET /api/favorite/check`
- **请求头**: 需要认证
- **请求参数**:

| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| newsId | integer | 是 | 新闻ID |

- **请求示例**:

```
GET /api/favorite/check?newsId=1
```

- **响应示例**:

```json
{
  "code": 200,
  "message": "success",
  "data": {
    "isFavorite": true
  }
}
```

#### 2. 添加收藏

- **接口地址**: `POST /api/favorite/add`
- **请求头**: 需要认证
- **请求参数**:

| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| newsId | integer | 是 | 新闻ID |

- **请求示例**:

```json
{
  "newsId": 1
}
```

- **响应示例**:

```json
{
  "code": 200,
  "message": "收藏成功",
  "data": {
    "id": 1,
    "userId": 1,
    "newsId": 1,
    "createTime": "2023-01-01T00:00:00"
  }
}
```

#### 3. 取消收藏

- **接口地址**: `DELETE /api/favorite/remove`
- **请求头**: 需要认证
- **请求参数**:

| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| newsId | integer | 是 | 新闻ID |

- **请求示例**:

```
DELETE /api/favorite/remove?newsId=1
```

- **响应示例**:

```json
{
  "code": 200,
  "message": "取消收藏成功",
  "data": null
}
```

#### 4. 获取收藏列表

- **接口地址**: `GET /api/favorite/list`
- **请求头**: 需要认证
- **请求参数**:

| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| page | integer | 否 | 页码，默认为1 |
| pageSize | integer | 否 | 每页条数，默认为10，最大值为100 |

- **请求示例**:

```
GET /api/favorite/list
GET /api/favorite/list?page=1&pageSize=10
```

- **响应示例**:

```json
{
  "code": 200,
  "message": "success",
  "data": {
    "list": [
      {
        "id": 1,
        "title": "新闻标题",
        "description": "",
        "image": "",
        "author": "",
        "publishTime": "2023-01-01T00:00:00",
        "categoryId": 1,
        "views": 1,
        "favoriteTime": "2023-01-01T00:00:00"
      }
    ],
    "total": 1,
    "hasMore": false
  }
}
```

#### 5. 清空所有收藏

- **接口地址**: `DELETE /api/favorite/clear`
- **请求头**: 需要认证
- **响应示例**:

```json
{
  "code": 200,
  "message": "成功删除1条收藏记录",
  "data": null
}
```

### 浏览历史模块

#### 1. 添加浏览记录

- **接口地址**: `POST /api/history/add`
- **请求头**: 需要认证
- **请求参数**:

| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| newsId | integer | 是 | 新闻ID |

- **请求示例**:

```json
{
  "newsId": 1
}
```

- **响应示例**:

```json
{
  "code": 200,
  "message": "添加成功",
  "data": {
    "id": 1,
    "userId": 1,
    "newsId": 1,
    "viewTime": "2023-01-01T00:00:00"
  }
}
```

#### 2. 获取浏览历史列表

- **接口地址**: `GET /api/history/list`
- **请求头**: 需要认证
- **请求参数**:

| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| page | integer | 否 | 页码，默认为1 |
| pageSize | integer | 否 | 每页条数，默认为10，最大值为100 |

- **请求示例**:

```
GET /api/history/list
GET /api/history/list?page=1&pageSize=10
```

- **响应示例**:

```json
{
  "code": 200,
  "message": "success",
  "data": {
    "list": [
      {
        "id": 1,
        "title": "新闻标题",
        "description": "",
        "image": "",
        "author": "",
        "publishTime": "2023-01-01T00:00:00",
        "categoryId": 1,
        "views": 1,
        "viewTime": "2023-01-01T00:00:00"
      }
    ],
    "total": 1,
    "hasMore": false
  }
}
```

#### 3. 删除单条浏览记录

- **接口地址**: `DELETE /api/history/delete/{history_id}`
- **请求头**: 需要认证
- **路径参数**:

| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| history_id | integer | 是 | 历史记录ID |

- **请求示例**:

```
DELETE /api/history/delete/1
```

- **响应示例**:

```json
{
  "code": 200,
  "message": "删除成功",
  "data": null
}
```

#### 4. 清空浏览历史

- **接口地址**: `DELETE /api/history/clear`
- **请求头**: 需要认证
- **响应示例**:

```json
{
  "code": 200,
  "message": "清空成功",
  "data": null
}
```

### AI 问答模块

> **设计目标**:把原本前端直接调 LLM 的逻辑迁移到后端代理。
> API Key 只放在后端环境变量,前端只跟自家后端打交道,避免 key 泄露。
> **当前接入**:[DeepSeek](https://api-docs.deepseek.com/)(OpenAI 兼容协议)。模型选用 `deepseek-v4-flash`。
> **简化实现**:后端做透明代理,**不做对话历史持久化**(前端目前是无状态聊天,关页面消息即丢)。后续如果需要会话历史功能,再补会话管理接口。

#### 1. AI 流式问答(SSE)

- **接口地址**: `POST /api/ai/chat`
- **请求头**:
  - 需要认证(`Authorization` 带 token)
  - `Accept: text/event-stream`
- **请求参数**:

| 参数名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| messages | array | 是 | 对话历史,顺序包含历史轮次 + 本次提问 |
| messages[].role | string | 是 | 角色,枚举值:`user` / `assistant` / `system` |
| messages[].content | string | 是 | 该轮消息的文本内容 |
| model | string | 否 | 模型名,缺省用后端默认值(`deepseek-v4-flash`) |

- **请求示例**:

```json
{
  "messages": [
    { "role": "user", "content": "帮我用一句话总结这篇新闻" },
    { "role": "assistant", "content": "新闻讲的是 …" },
    { "role": "user", "content": "再延伸一下相关背景" }
  ]
}
```

- **响应格式**: `text/event-stream`(Server-Sent Events)

后端转发的是 OpenAI 兼容格式,每行 `data:` 后跟 JSON,流结束发送 `[DONE]`:

```
data: {"choices":[{"delta":{"content":"这"}}]}

data: {"choices":[{"delta":{"content":"篇新闻"}}]}

data: {"choices":[{"delta":{"content":"讲的是…"}}]}

data: [DONE]
```

| 字段路径 | 类型 | 说明 |
|----------|------|------|
| choices[0].delta.content | string | 增量文本片段 |
| `[DONE]` | - | 流结束标记 |

- **错误响应**(非 SSE,JSON,符合 ApiResponse 信封):

| 状态码 | 含义 |
|--------|------|
| 401 | 未登录 / token 失效 |
| 422 | 参数校验失败 |
| 429 | 触发限流(默认每分钟 10 次) |
| 502 | 上游模型服务异常 |
| 500 | 服务器内部错误 |

```json
{
  "code": 429,
  "message": "请求过于频繁,请稍后再试",
  "data": null
}
```

---

### AI 模块实现要点(给后端开发参考)

1. **依赖**

   ```bash
   pip install openai
   ```

   DeepSeek 提供 OpenAI 兼容协议,直接用官方 `openai` SDK 即可,改个 `base_url` 就行。

2. **环境变量**(`.env` 文件中)

   ```
   AI_API_KEY=sk-xxxxxxxx
   AI_BASE_URL=https://api.deepseek.com
   AI_DEFAULT_MODEL=deepseek-v4-flash
   ```

   `.env` 必须加入 `.gitignore`,**API Key 永远不要提交到仓库**。

3. **请求 Schema(`schemas/ai.py`)**

   ```python
   from typing import Literal
   from pydantic import BaseModel


   class AIMessage(BaseModel):
       role: Literal["user", "assistant", "system"]
       content: str


   class AIChatRequest(BaseModel):
       messages: list[AIMessage]
       model: str | None = None
   ```

4. **流式响应实现(FastAPI + OpenAI SDK)**

   ```python
   from fastapi import APIRouter, Depends, Request
   from fastapi.responses import StreamingResponse
   from openai import AsyncOpenAI

   from config.settings import settings
   from models.user import User
   from utils.auth import get_current_user
   from utils.limiter import limiter
   from schemas.ai import AIChatRequest

   router = APIRouter(prefix="/api/ai", tags=["ai"])

   # 进程级共享的客户端
   _client = AsyncOpenAI(
       api_key=settings.ai_api_key,
       base_url=settings.ai_base_url,
   )


   @router.post("/chat")
   @limiter.limit("10/minute")
   async def ai_chat(
       request: Request,
       body: AIChatRequest,
       user: User = Depends(get_current_user),
   ):
       async def event_stream():
           # OpenAI SDK 直接流式响应
           stream = await _client.chat.completions.create(
               model=body.model or settings.ai_default_model,
               messages=[m.model_dump() for m in body.messages],
               stream=True,
           )
           # 把 SDK 的 chunk 重新格式化成 SSE 行,与前端约定一致
           async for chunk in stream:
               # 用 model_dump_json 把 chunk 序列化,前端按 OpenAI 格式解析
               yield f"data: {chunk.model_dump_json()}\n\n"
           yield "data: [DONE]\n\n"

       return StreamingResponse(event_stream(), media_type="text/event-stream")
   ```

5. **路由注册**(`main.py`)

   ```python
   from routers import news, favorite, history, user, ai

   app.include_router(ai.router)
   ```

6. **限流**:`/api/ai/chat` 默认每用户每分钟 10 次(用 `@limiter.limit("10/minute")` 装饰)。

7. **安全**:
   - API Key 只在后端环境变量,**绝不出现在前端代码或网络请求中**
   - 用户消息进入 LLM 前可以加 prompt 注入风险关键词过滤(可选)
   - 响应输出保留 Markdown,前端用 DOMPurify 清洗(前端已做)

8. **不实现的功能**(待将来需要时再加):
   - 会话列表 / 历史消息持久化
   - 会话重命名 / 删除
   - 会话分页查询

   原因:**前端目前是无状态聊天,关页面消息即丢,不需要后端存储**。