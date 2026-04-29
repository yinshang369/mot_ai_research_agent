class CodeAgent:
    """Explains a typical MOT training and inference pipeline."""

    def explain_framework(self, framework_name: str) -> str:
        return f"""当前框架：{framework_name}

训练阶段可以拆解为：
1. 读取视频序列与标注，构造当前帧目标和历史轨迹信息；
2. Backbone 提取图像特征；
3. Transformer / Query 模块建模目标表示；
4. Matching 模块将预测结果与 GT 进行匹配；
5. 根据分类损失、框回归损失和关联损失进行联合优化。

推理阶段可以拆解为：
1. 对当前帧进行目标预测；
2. 根据 query 或轨迹状态继承历史信息；
3. 使用置信度、IoU、运动一致性等信息完成关联；
4. 更新轨迹状态，处理新生目标、遮挡目标和消失目标；
5. 输出每一帧的 tracking results。"""
