% ============================================
% 主函数：根据流程图实现的 Simulink 子系统整理（完整版）
% ============================================
function arrangeSubsystemByFlowchart(subsystemName)
    % 根据流程图整理子系统
    % 输入参数：
    %   subsystemName: 子系统路径，例如 'myModel/Subsystem1'
    
    % 步骤1：打开模型（如果未打开）
    modelName = bdroot(subsystemName);
    if ~bdIsLoaded(modelName)
        try
            open_system(modelName);
        catch ME
            error('无法打开模型: %s\n错误信息: %s', modelName, ME.message);
        end
    end
    
    % 步骤2：检查是否为子系统
    try
        blockType = get_param(subsystemName, 'BlockType');
        if ~strcmp(blockType, 'SubSystem')
            error('指定的路径不是子系统！请提供子系统路径，例如：''myModel/Subsystem1''');
        end
    catch ME
        error('无法访问指定的路径: %s\n错误信息: %s', subsystemName, ME.message);
    end
    
    fprintf('========================================\n');
    fprintf('开始整理子系统: %s\n', subsystemName);
    fprintf('========================================\n');
    
    % 步骤3：获取输入和输出端口数量
    inputBlocks = find_system(subsystemName, 'BlockType', 'Inport');
    outputBlocks = find_system(subsystemName, 'BlockType', 'Outport');
    
    numInputs = length(inputBlocks);
    numOutputs = length(outputBlocks);
    
    fprintf('输入端口数: %d, 输出端口数: %d\n', numInputs, numOutputs);
    
    % 步骤4：判断输入端口是否大于输出端口
    if numInputs > numOutputs
        % Yes 分支：先调整输入端口
        fprintf('输入端口 > 输出端口，按 Yes 分支处理\n');
        arrangeSubsystem_InputFirst(subsystemName, inputBlocks, outputBlocks);
    else
        % No 分支：先调整输出端口
        fprintf('输入端口 <= 输出端口，按 No 分支处理\n');
        arrangeSubsystem_OutputFirst(subsystemName, inputBlocks, outputBlocks);
    end
    
    fprintf('========================================\n');
    fprintf('子系统整理完成！\n');
    fprintf('========================================\n');
end

% ============================================
% Yes 分支：输入端口优先
% ============================================
function arrangeSubsystem_InputFirst(subsystemName, inputBlocks, outputBlocks)
    % 流程：
    % 1. 调节输入端口位置，竖直对齐，等距排布（按子系统接入编号排序）
    % 2. 调整子系统大小与输入端口对齐
    % 3. 调整输入端口位置：水平距离足够写下长信号名，横对齐
    % 4. 调整输出端口位置，使连线水平，距离足够写下长信号名
    
    % 步骤1：调节输入端口位置，竖直对齐，等距排布（按子系统接入编号排序）
    fprintf('\n[步骤1] 调节输入端口位置，竖直对齐，等距排布（按子系统接入编号排序）...\n');
    alignInputPortsVertically(subsystemName, inputBlocks);
    
    % 步骤2：调整子系统大小与输入端口对齐
    fprintf('[步骤2] 调整子系统大小与输入端口对齐...\n');
    resizeSubsystemToInputPorts(subsystemName, inputBlocks);
    
    % 步骤3：调整输入端口位置（水平距离足够写下长信号名，横对齐）
    fprintf('[步骤3] 调整输入端口水平位置，留出信号名空间...\n');
    adjustInputPortsHorizontal(subsystemName, inputBlocks);
    
    % 步骤4：调整输出端口位置，使连线水平，距离足够写下长信号名
    fprintf('[步骤4] 调整输出端口位置，使连线水平...\n');
    adjustOutputPortsForHorizontalLines(subsystemName, inputBlocks, outputBlocks);
end

% ============================================
% No 分支：输出端口优先
% ============================================
function arrangeSubsystem_OutputFirst(subsystemName, inputBlocks, outputBlocks)
    % 流程：
    % 1. 先调整输出端口（按子系统输出编号排序）
    % 2. 再调整子系统
    % 3. 再调整输入
    
    % 步骤1：调节输出端口位置，竖直对齐，等距排布（按子系统输出编号排序）
    fprintf('\n[步骤1] 调节输出端口位置，竖直对齐，等距排布（按子系统输出编号排序）...\n');
    alignOutputPortsVertically(subsystemName, outputBlocks);
    
    % 步骤2：调整子系统大小与输出端口对齐
    fprintf('[步骤2] 调整子系统大小与输出端口对齐...\n');
    resizeSubsystemToOutputPorts(subsystemName, outputBlocks);
    
    % 步骤3：调整输出端口位置（水平距离足够写下长信号名，横对齐）
    fprintf('[步骤3] 调整输出端口水平位置，留出信号名空间...\n');
    adjustOutputPortsHorizontal(subsystemName, outputBlocks);
    
    % 步骤4：调整输入端口位置，使连线水平，距离足够写下长信号名
    fprintf('[步骤4] 调整输入端口位置，使连线水平...\n');
    adjustInputPortsForHorizontalLines(subsystemName, inputBlocks, outputBlocks);
end

% ============================================
% 辅助函数：对齐输入端口（按子系统接入编号排序）
% ============================================
function alignInputPortsVertically(subsystemName, inputBlocks)
    % 按照连接到子系统的位置排序，而不是输入端口的编码
    % 间隔距离为1.5个输入端口的高度
    
    if isempty(inputBlocks)
        return;
    end
    
    % 获取每个输入端口在子系统中的接入位置（Port 编号）
    % 这个编号就是连接到子系统的顺序
    portConnections = zeros(length(inputBlocks), 2);  % [接入编号, 块索引]
    
    for i = 1:length(inputBlocks)
        try
            % 获取输入端口在子系统中的 Port 编号（这就是接入编号）
            portNum = get_param(inputBlocks{i}, 'Port');
            portConnections(i, 1) = str2double(portNum);
            portConnections(i, 2) = i;
        catch
            portConnections(i, 1) = i;
            portConnections(i, 2) = i;
        end
    end
    
    % 按照接入编号排序（这就是连接到子系统的顺序）
    [~, sortIdx] = sort(portConnections(:, 1));
    inputBlocks = inputBlocks(sortIdx);
    
    % 参数设置
    % 先获取一个输入端口的高度
    try
        firstPortPos = get_param(inputBlocks{1}, 'Position');
        portHeight = firstPortPos(4) - firstPortPos(2);
    catch
        portHeight = 20;  % 默认高度
    end
    
    portSpacing = portHeight * 1.5;  % 间隔距离为1.5个输入端口的高度
    startY = 50;
    x = 50;  % 临时 X 坐标（后续会调整）
    width = 30;
    
    % 等距排布
    for i = 1:length(inputBlocks)
        y = startY + (i - 1) * portSpacing;
        newPos = [x, y, x + width, y + portHeight];
        
        try
            set_param(inputBlocks{i}, 'Position', newPos);
        catch
            warning('无法设置 Input 端口 %d 的位置', i);
        end
    end
end

% ============================================
% 辅助函数：对齐输出端口（按子系统输出编号排序）
% ============================================
function alignOutputPortsVertically(subsystemName, outputBlocks)
    % 按照连接到子系统的位置排序
    % 间隔距离为1.5个输出端口的高度
    
    if isempty(outputBlocks)
        return;
    end
    
    % 获取每个输出端口在子系统中的输出位置（Port 编号）
    portConnections = zeros(length(outputBlocks), 2);  % [输出编号, 块索引]
    
    for i = 1:length(outputBlocks)
        try
            % 获取输出端口在子系统中的 Port 编号（这就是输出编号）
            portNum = get_param(outputBlocks{i}, 'Port');
            portConnections(i, 1) = str2double(portNum);
            portConnections(i, 2) = i;
        catch
            portConnections(i, 1) = i;
            portConnections(i, 2) = i;
        end
    end
    
    % 按照输出编号排序（这就是连接到子系统的顺序）
    [~, sortIdx] = sort(portConnections(:, 1));
    outputBlocks = outputBlocks(sortIdx);
    
    % 参数设置
    % 先获取一个输出端口的高度
    try
        firstPortPos = get_param(outputBlocks{1}, 'Position');
        portHeight = firstPortPos(4) - firstPortPos(2);
    catch
        portHeight = 20;  % 默认高度
    end
    
    portSpacing = portHeight * 1.5;  % 间隔距离为1.5个输出端口的高度
    startY = 50;
    x = 200;  % 临时 X 坐标（后续会调整）
    width = 30;
    
    % 等距排布
    for i = 1:length(outputBlocks)
        y = startY + (i - 1) * portSpacing;
        newPos = [x, y, x + width, y + portHeight];
        
        try
            set_param(outputBlocks{i}, 'Position', newPos);
        catch
            warning('无法设置 Output 端口 %d 的位置', i);
        end
    end
end

% ============================================
% 辅助函数：调整子系统大小与输入端口对齐（修复版）
% ============================================
function resizeSubsystemToInputPorts(subsystemName, inputBlocks)
    if isempty(inputBlocks)
        return;
    end
    
    % 检查是否为子系统
    try
        blockType = get_param(subsystemName, 'BlockType');
        if ~strcmp(blockType, 'SubSystem')
            warning('指定的路径不是子系统，跳过调整大小');
            return;
        end
    catch
        warning('无法获取子系统类型，跳过调整大小');
        return;
    end
    
    % 获取输入端口的位置
    positions = zeros(length(inputBlocks), 4);
    validCount = 0;
    for i = 1:length(inputBlocks)
        try
            pos = get_param(inputBlocks{i}, 'Position');
            positions(i, :) = pos;
            validCount = validCount + 1;
        catch
            warning('无法获取 Input 端口 %d 的位置', i);
            continue;
        end
    end
    
    if validCount == 0
        return;
    end
    
    % 计算所需高度（基于输入端口）
    % 间隔距离为1.5个输入端口的高度
    portHeight = positions(1, 4) - positions(1, 2);
    portSpacing = portHeight * 1.5;  % 1.5倍高度
    numInputs = validCount;
    inputHeight = numInputs * portHeight + (numInputs - 1) * portSpacing;
    
    % 计算子系统新尺寸
    margin = 50;
    minHeight = inputHeight + 2 * margin;
    minWidth = 200;  % 最小宽度
    
    % 获取当前子系统位置
    try
        currentPos = get_param(subsystemName, 'Position');
        currentX = currentPos(1);
        currentY = currentPos(2);
        
        % 调整子系统大小
        newPos = [currentX, currentY, currentX + minWidth, currentY + minHeight];
        set_param(subsystemName, 'Position', newPos);
    catch ME
        warning('无法调整子系统大小: %s', ME.message);
    end
end

% ============================================
% 辅助函数：调整子系统大小与输出端口对齐（修复版）
% ============================================
function resizeSubsystemToOutputPorts(subsystemName, outputBlocks)
    if isempty(outputBlocks)
        return;
    end
    
    % 检查是否为子系统
    try
        blockType = get_param(subsystemName, 'BlockType');
        if ~strcmp(blockType, 'SubSystem')
            warning('指定的路径不是子系统，跳过调整大小');
            return;
        end
    catch
        warning('无法获取子系统类型，跳过调整大小');
        return;
    end
    
    % 获取输出端口的位置
    positions = zeros(length(outputBlocks), 4);
    validCount = 0;
    for i = 1:length(outputBlocks)
        try
            pos = get_param(outputBlocks{i}, 'Position');
            positions(i, :) = pos;
            validCount = validCount + 1;
        catch
            warning('无法获取 Output 端口 %d 的位置', i);
            continue;
        end
    end
    
    if validCount == 0
        return;
    end
    
    % 计算所需高度（基于输出端口）
    % 间隔距离为1.5个输出端口的高度
    portHeight = positions(1, 4) - positions(1, 2);
    portSpacing = portHeight * 1.5;  % 1.5倍高度
    numOutputs = validCount;
    outputHeight = numOutputs * portHeight + (numOutputs - 1) * portSpacing;
    
    % 计算子系统新尺寸
    margin = 50;
    minHeight = outputHeight + 2 * margin;
    minWidth = 200;
    
    % 获取当前子系统位置
    try
        currentPos = get_param(subsystemName, 'Position');
        currentX = currentPos(1);
        currentY = currentPos(2);
        
        % 调整子系统大小
        newPos = [currentX, currentY, currentX + minWidth, currentY + minHeight];
        set_param(subsystemName, 'Position', newPos);
    catch ME
        warning('无法调整子系统大小: %s', ME.message);
    end
end

% ============================================
% 辅助函数：调整输入端口水平位置（修复版）
% ============================================
function adjustInputPortsHorizontal(subsystemName, inputBlocks)
    if isempty(inputBlocks)
        return;
    end
    
    % 检查是否为子系统
    try
        blockType = get_param(subsystemName, 'BlockType');
        if ~strcmp(blockType, 'SubSystem')
            warning('指定的路径不是子系统，跳过调整');
            return;
        end
    catch
        warning('无法获取子系统类型，跳过调整');
        return;
    end
    
    % 获取子系统位置
    try
        subsystemPos = get_param(subsystemName, 'Position');
        subsystemLeft = subsystemPos(1);
    catch ME
        warning('无法获取子系统位置: %s', ME.message);
        return;
    end
    
    % 参数：留出足够空间写长信号名
    signalNameSpace = 80;
    portWidth = 30;
    
    % 获取端口高度和间距（保持与之前一致）
    try
        firstPortPos = get_param(inputBlocks{1}, 'Position');
        portHeight = firstPortPos(4) - firstPortPos(2);
    catch
        portHeight = 20;
    end
    portSpacing = portHeight * 1.5;  % 1.5倍高度
    startY = 50;
    
    % 按子系统接入编号排序（与 alignInputPortsVertically 保持一致）
    portConnections = zeros(length(inputBlocks), 2);
    for i = 1:length(inputBlocks)
        try
            portNum = get_param(inputBlocks{i}, 'Port');
            portConnections(i, 1) = str2double(portNum);
            portConnections(i, 2) = i;
        catch
            portConnections(i, 1) = i;
            portConnections(i, 2) = i;
        end
    end
    [~, sortIdx] = sort(portConnections(:, 1));
    inputBlocks = inputBlocks(sortIdx);
    
    % 调整位置：横对齐（水平对齐）
    x = subsystemLeft - signalNameSpace - portWidth;
    
    for i = 1:length(inputBlocks)
        y = startY + (i - 1) * portSpacing;
        newPos = [x, y, x + portWidth, y + portHeight];
        
        try
            set_param(inputBlocks{i}, 'Position', newPos);
        catch
            warning('无法调整 Input 端口 %d 的水平位置', i);
        end
    end
end

% ============================================
% 辅助函数：调整输出端口水平位置（修复版）
% ============================================
function adjustOutputPortsHorizontal(subsystemName, outputBlocks)
    if isempty(outputBlocks)
        return;
    end
    
    % 检查是否为子系统
    try
        blockType = get_param(subsystemName, 'BlockType');
        if ~strcmp(blockType, 'SubSystem')
            warning('指定的路径不是子系统，跳过调整');
            return;
        end
    catch
        warning('无法获取子系统类型，跳过调整');
        return;
    end
    
    % 获取子系统位置
    try
        subsystemPos = get_param(subsystemName, 'Position');
        subsystemRight = subsystemPos(3);
    catch ME
        warning('无法获取子系统位置: %s', ME.message);
        return;
    end
    
    % 参数：留出足够空间写长信号名
    signalNameSpace = 80;
    portWidth = 30;
    
    % 获取端口高度和间距（保持与之前一致）
    try
        firstPortPos = get_param(outputBlocks{1}, 'Position');
        portHeight = firstPortPos(4) - firstPortPos(2);
    catch
        portHeight = 20;
    end
    portSpacing = portHeight * 1.5;  % 1.5倍高度
    startY = 50;
    
    % 按子系统输出编号排序（与 alignOutputPortsVertically 保持一致）
    portConnections = zeros(length(outputBlocks), 2);
    for i = 1:length(outputBlocks)
        try
            portNum = get_param(outputBlocks{i}, 'Port');
            portConnections(i, 1) = str2double(portNum);
            portConnections(i, 2) = i;
        catch
            portConnections(i, 1) = i;
            portConnections(i, 2) = i;
        end
    end
    [~, sortIdx] = sort(portConnections(:, 1));
    outputBlocks = outputBlocks(sortIdx);
    
    % 调整位置：横对齐（水平对齐）
    x = subsystemRight + signalNameSpace;
    
    for i = 1:length(outputBlocks)
        y = startY + (i - 1) * portSpacing;
        newPos = [x, y, x + portWidth, y + portHeight];
        
        try
            set_param(outputBlocks{i}, 'Position', newPos);
        catch
            warning('无法调整 Output 端口 %d 的水平位置', i);
        end
    end
end

% ============================================
% 辅助函数：调整输出端口使连线水平
% ============================================
function adjustOutputPortsForHorizontalLines(subsystemName, inputBlocks, outputBlocks)
    if isempty(outputBlocks) || isempty(inputBlocks)
        return;
    end
    
    % 检查是否为子系统
    try
        blockType = get_param(subsystemName, 'BlockType');
        if ~strcmp(blockType, 'SubSystem')
            warning('指定的路径不是子系统，跳过调整');
            return;
        end
    catch
        warning('无法获取子系统类型，跳过调整');
        return;
    end
    
    % 获取子系统位置
    try
        subsystemPos = get_param(subsystemName, 'Position');
        subsystemRight = subsystemPos(3);
    catch ME
        warning('无法获取子系统位置: %s', ME.message);
        return;
    end
    
    % 获取输入端口位置（用于对齐）
    inputPositions = zeros(length(inputBlocks), 4);
    for i = 1:length(inputBlocks)
        try
            pos = get_param(inputBlocks{i}, 'Position');
            inputPositions(i, :) = pos;
        catch
            continue;
        end
    end
    
    % 参数
    signalNameSpace = 80;
    portWidth = 30;
    
    % 获取端口高度
    try
        firstPortPos = get_param(outputBlocks{1}, 'Position');
        portHeight = firstPortPos(4) - firstPortPos(2);
    catch
        portHeight = 20;
    end
    
    % 按子系统输出编号排序（与之前保持一致）
    portConnections = zeros(length(outputBlocks), 2);
    for i = 1:length(outputBlocks)
        try
            portNum = get_param(outputBlocks{i}, 'Port');
            portConnections(i, 1) = str2double(portNum);
            portConnections(i, 2) = i;
        catch
            portConnections(i, 1) = i;
            portConnections(i, 2) = i;
        end
    end
    [~, sortIdx] = sort(portConnections(:, 1));
    outputBlocks = outputBlocks(sortIdx);
    
    % 调整输出端口位置，使其与对应的输入端口水平对齐（如果可能）
    numOutputs = length(outputBlocks);
    startY = 50;
    portSpacing = portHeight * 1.5;
    
    x = subsystemRight + signalNameSpace;
    
    for i = 1:numOutputs
        % 尝试与输入端口对齐，或均匀分布
        if i <= length(inputBlocks) && inputPositions(i, 2) > 0
            % 与对应输入端口对齐
            y = inputPositions(i, 2);
        else
            % 均匀分布
            y = startY + (i - 1) * portSpacing;
        end
        
        newPos = [x, y, x + portWidth, y + portHeight];
        
        try
            set_param(outputBlocks{i}, 'Position', newPos);
        catch
            warning('无法调整 Output 端口 %d 的位置', i);
        end
    end
end

% ============================================
% 辅助函数：调整输入端口使连线水平
% ============================================
function adjustInputPortsForHorizontalLines(subsystemName, inputBlocks, outputBlocks)
    if isempty(inputBlocks) || isempty(outputBlocks)
        return;
    end
    
    % 检查是否为子系统
    try
        blockType = get_param(subsystemName, 'BlockType');
        if ~strcmp(blockType, 'SubSystem')
            warning('指定的路径不是子系统，跳过调整');
            return;
        end
    catch
        warning('无法获取子系统类型，跳过调整');
        return;
    end
    
    % 获取子系统位置
    try
        subsystemPos = get_param(subsystemName, 'Position');
        subsystemLeft = subsystemPos(1);
    catch ME
        warning('无法获取子系统位置: %s', ME.message);
        return;
    end
    
    % 获取输出端口位置（用于对齐）
    outputPositions = zeros(length(outputBlocks), 4);
    for i = 1:length(outputBlocks)
        try
            pos = get_param(outputBlocks{i}, 'Position');
            outputPositions(i, :) = pos;
        catch
            continue;
        end
    end
    
    % 参数
    signalNameSpace = 80;
    portWidth = 30;
    
    % 获取端口高度
    try
        firstPortPos = get_param(inputBlocks{1}, 'Position');
        portHeight = firstPortPos(4) - firstPortPos(2);
    catch
        portHeight = 20;
    end
    
    % 按子系统接入编号排序（与之前保持一致）
    portConnections = zeros(length(inputBlocks), 2);
    for i = 1:length(inputBlocks)
        try
            portNum = get_param(inputBlocks{i}, 'Port');
            portConnections(i, 1) = str2double(portNum);
            portConnections(i, 2) = i;
        catch
            portConnections(i, 1) = i;
            portConnections(i, 2) = i;
        end
    end
    [~, sortIdx] = sort(portConnections(:, 1));
    inputBlocks = inputBlocks(sortIdx);
    
    % 调整输入端口位置，使其与对应的输出端口水平对齐（如果可能）
    numInputs = length(inputBlocks);
    startY = 50;
    portSpacing = portHeight * 1.5;
    
    x = subsystemLeft - signalNameSpace - portWidth;
    
    for i = 1:numInputs
        % 尝试与输出端口对齐，或均匀分布
        if i <= length(outputBlocks) && outputPositions(i, 2) > 0
            % 与对应输出端口对齐
            y = outputPositions(i, 2);
        else
            % 均匀分布
            y = startY + (i - 1) * portSpacing;
        end
        
        newPos = [x, y, x + portWidth, y + portHeight];
        
        try
            set_param(inputBlocks{i}, 'Position', newPos);
        catch
            warning('无法调整 Input 端口 %d 的位置', i);
        end
    end
end

% ============================================
% 使用示例
% ============================================
% 
% % 整理指定子系统
% arrangeSubsystemByFlowchart('myModel/Subsystem1');
% 
% % 整理当前选中的子系统（需要先选中）
% arrangeSubsystemByFlowchart(gcb);

