# 深圳地铁路线查询网站

这是一个 Python Flask Web 项目，用于查询深圳地铁站点之间的推荐路线，并支持部署到 Render 供外网访问。

## 功能

- 起点站、终点站路线查询
- 推荐路线、经过站点、换乘站展示
- 预计耗时和总站数计算
- 深圳地铁线路浏览
- JSON 数据维护
- Render Web Service 部署配置

## 本地运行

安装依赖：

```bash
pip install -r requirements.txt
```

启动网站：

```bash
python app.py
```

浏览器打开：

```text
http://localhost:5000
```

## 运行测试

```bash
python -m unittest discover -s tests -v
```

## API

获取站点：

```text
GET /api/stations
```

获取线路：

```text
GET /api/lines
```

查询路线：

```text
GET /api/route?start=罗湖&end=少年宫
```

## Render 部署

1. 将项目推送到 GitHub。
2. 在 Render 创建 Web Service。
3. 连接 GitHub 仓库。
4. 设置构建命令：

```bash
pip install -r requirements.txt
```

5. 设置启动命令：

```bash
gunicorn app:app
```

项目也包含 `Procfile`：

```text
web: gunicorn app:app
```

部署完成后，Render 会提供一个公网访问地址。

## 数据维护

线路数据位于：

```text
data/metro_lines.json
```

同名站点会自动作为换乘站处理。新增线路时，保持站点名称一致即可让路线规划识别换乘关系。
