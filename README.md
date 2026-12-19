# 沙漠风暴 REPACK

[沙漠风暴](https://github.com/HurTeng/StormPlane)网页端重制，仅复现核心玩法，删减大量其它元素；因渲染问题，仅电脑端表现良好，移动端会比较缓慢甚至卡顿。

游戏逻辑用 Python 编写，经 [Pyodide](https://pyodide.org/) 在浏览器里运行，渲染走 Canvas 2D。

## 操作

- 方向键 / WASD / 鼠标拖拽移动，自动连射
- P / Esc 暂停，M 静音
- 拾取道具升级火力（蓝刃 → 赤炎 → 紫电），满火力再拾取触发清屏

## 本地运行

需要通过 HTTP 访问（直接打开 `index.html` 会因 fetch 限制加载不了 Python 代码）：

```bash
python3 -m http.server 8000
# 打开 http://localhost:8000
```

或用 Docker：

```bash
docker build -t stormplane .
docker run --rm -p 8080:80 stormplane
```

## 结构

- `index.html` 页面骨架、资源预加载与 Pyodide 启动
- `main.py` 游戏全部逻辑（实体、弹幕、碰撞、HUD 同步）
- `utils.py` 碰撞 / clamp / 随机数小工具
- `style.css` 菜单、HUD、加载遮罩样式
- `img/`、`sound/` 精灵图与音效
