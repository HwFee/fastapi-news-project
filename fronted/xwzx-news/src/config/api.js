/**
 * API配置文件
 * 包含后端API基础URL和AI问答功能配置
 */

// API基础URL配置
export const apiConfig = {
  // 后端API基础URL
  baseURL: 'http://127.0.0.1:8000',
}

// AI 问答配置
// 注意:已迁移到后端代理,前端不再持有 API Key
// DeepSeek API Key 现在只放在后端 .env 中
export const aiChatConfig = {
  // 后端 AI 代理接口(走 SSE 流式响应)
  apiEndpoint: `${apiConfig.baseURL}/api/ai/chat`,

  // 模型名(可选,后端有默认值。前端不传也行)
  model: 'deepseek-v4-flash',
}
