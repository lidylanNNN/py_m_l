% ============================================
% 辅助函数：排列外部输入端口块（锁定版本 - 间隔2倍高度）
% ============================================
function alignExternalInputBlocks(subsystemName, externalBlocks, connectionInfo)
    % 竖直对齐，等距排布，间隔距离为2个输入端口的高度
    % 注意：externalBlocks 应该已经按接入编号排序好了
    % 
    % 输入参数：
    %   subsystemName: 子系统路径
    %   externalBlocks: 外部输入端口块列表（已按接入编号排序）
    %   connectionInfo: 连接信息 [接入编号, 块索引]
    
    if isempty(externalBlocks)
        fprintf('没有外部输入端口块需要排列\n');
        return;
    end
    
    fprintf('开始排列外部输入端口块（按接入编号顺序）...\n');
    
    % 步骤1：获取子系统位置
    try
        subsystemPos = get_param(subsystemName, 'Position');
        subsystemLeft = subsystemPos(1);
    catch ME
        warning('无法获取子系统位置: %s', ME.message);
        subsystemLeft = 200;  % 默认值
    end
    
    % 步骤2：获取第一个块的高度
    try
        firstBlockPos = get_param(externalBlocks{1}, 'Position');
        blockHeight = firstBlockPos(4) - firstBlockPos(2);
        blockWidth = firstBlockPos(3) - firstBlockPos(1);
    catch
        blockHeight = 30;  % 默认高度
        blockWidth = 30;   % 默认宽度
    end
    
    fprintf('  块高度: %.2f 像素\n', blockHeight);
    
    % 步骤3：计算间距（锁定为2倍高度）
    blockSpacing = blockHeight * 2;  % 间隔距离为2个块的高度
    fprintf('  块间距: %.2f 像素 (2 × 块高度)\n', blockSpacing);
    
    % 步骤4：计算起始位置（子系统左侧，留出空间）
    signalNameSpace = 80;  % 信号名空间
    startX = subsystemLeft - signalNameSpace - blockWidth;
    startY = 50;
    
    fprintf('  起始位置: X=%.0f, Y=%.0f\n', startX, startY);
    
    % 步骤5：排列每个外部输入端口块（按接入编号顺序）
    fprintf('\n排列每个外部输入端口块（按接入编号顺序）:\n');
    for i = 1:length(externalBlocks)
        x = startX;
        y = startY + (i - 1) * blockSpacing;
        newPos = [x, y, x + blockWidth, y + blockHeight];
        
        try
            % 获取块信息用于显示
            blockName = get_param(externalBlocks{i}, 'Name');
            portNum = connectionInfo(i, 1);
            
            fprintf('  [位置 %d] 接入编号=%d, 名称="%s"\n', i, portNum, blockName);
            fprintf('      新位置: [%.0f, %.0f, %.0f, %.0f]\n', ...
                newPos(1), newPos(2), newPos(3), newPos(4));
            
            % 应用新位置
            set_param(externalBlocks{i}, 'Position', newPos);
            fprintf('      ✓ 位置已更新\n');
        catch ME
            warning('无法设置外部输入端口块 %d 的位置: %s', i, ME.message);
        end
    end
    
    fprintf('\n排列完成！外部输入端口块现在按接入编号顺序竖直排列，连接时不会交叉。\n');
end

