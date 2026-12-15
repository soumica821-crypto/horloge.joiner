COMMON = r'''
if not game:IsLoaded() then game.Loaded:Wait() end
local HttpService = game:GetService("HttpService")
local TeleportService = game:GetService("TeleportService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local TweenService = game:GetService("TweenService")
local SoundService = game:GetService("SoundService")
local RunService = game:GetService("RunService")
local LP = Players.LocalPlayer
local req = (syn and syn.request) or http_request or request or (http and http.request) or (fluxus and fluxus.request) or (krnl and krnl.request)
local API = "__API__"

local BG_DARK = Color3.fromRGB(9, 9, 11)
local BG_PANEL = Color3.fromRGB(18, 18, 22)
local BG_ROW = Color3.fromRGB(26, 26, 31)
local BORDER_COL = Color3.fromRGB(255, 255, 255)
local WHITE = Color3.fromRGB(255, 255, 255)
local GREY = Color3.fromRGB(165, 165, 175)
local DIM_GREY = Color3.fromRGB(95, 95, 105)
local BTN_DARK = Color3.fromRGB(36, 36, 44)

local FONT_REG = Enum.Font.BuilderSans
local FONT_MED = Enum.Font.BuilderSansMedium
local FONT_BOLD = Enum.Font.BuilderSansBold
local FONT_HEAVY = Enum.Font.BuilderSansExtraBold

local DEFAULT_SOUND_ID = "rbxassetid://9125402735"
local CONFIG_FILE = "horloge_config.json"
local ALARM_DURATION = 6
local RESET_MIN_AGE = 10

local configState = {
    alarmEnabled = true,
    soundId = DEFAULT_SOUND_ID,
    hasCustomCode = false
}

local function normalizeSoundId(raw)
    local s = tostring(raw or ""):gsub("^%s+", ""):gsub("%s+$", "")
    if s == "" then return DEFAULT_SOUND_ID end
    if string.match(s, "^rbxassetid://%d+$") then return s end
    local digits = string.match(s, "(%d+)")
    if digits then return "rbxassetid://" .. digits end
    return DEFAULT_SOUND_ID
end

local function saveLocalConfig()
    if not writefile then return end
    pcall(function()
        writefile(CONFIG_FILE, HttpService:JSONEncode({
            alarmEnabled = configState.alarmEnabled,
            soundId = configState.soundId,
            hasCustomCode = configState.hasCustomCode
        }))
    end)
end

local function loadLocalConfig()
    if not (isfile and readfile and isfile(CONFIG_FILE)) then return end
    pcall(function()
        local decoded = HttpService:JSONDecode(readfile(CONFIG_FILE))
        if type(decoded) == "table" then
            if type(decoded.alarmEnabled) == "boolean" then
                configState.alarmEnabled = decoded.alarmEnabled
            end
            if type(decoded.hasCustomCode) == "boolean" then
                configState.hasCustomCode = decoded.hasCustomCode
            end
            if decoded.soundId then
                configState.soundId = normalizeSoundId(decoded.soundId)
            end
        end
    end)
end
loadLocalConfig()

local alarmSound = Instance.new("Sound")
alarmSound.Name = "HorlogeAlarmSound"
alarmSound.SoundId = configState.soundId
alarmSound.Volume = 0.85
alarmSound.Parent = SoundService

local alarmToken = 0
local function playAlarm(force)
    if not force and not configState.alarmEnabled then return end
    alarmToken = alarmToken + 1
    local currentToken = alarmToken

    pcall(function()
        alarmSound:Stop()
        alarmSound.SoundId = normalizeSoundId(configState.soundId)
        alarmSound.TimePosition = 0
        alarmSound:Play()
    end)

    task.delay(ALARM_DURATION, function()
        if alarmToken == currentToken then
            pcall(function()
                alarmSound:Stop()
            end)
        end
    end)
end

local function launchTarget(placeId, jobId)
    local pid = tonumber(placeId) or game.PlaceId
    local jid = tostring(jobId or "")
    if jid ~= "" then
        return pcall(function()
            TeleportService:TeleportToPlaceInstance(pid, jid, LP)
        end)
    end
    return pcall(function()
        TeleportService:Teleport(pid, LP)
    end)
end

local function triggerExperience(ui, accentColor)
    if ui and ui.main then
        local stroke = ui.main:FindFirstChildOfClass("UIStroke")
        if stroke then
            local origColor = stroke.Color
            stroke.Color = accentColor or WHITE
            TweenService:Create(stroke, TweenInfo.new(0.22), {Thickness = 2, Transparency = 0.05}):Play()
            task.delay(0.9, function()
                if stroke and stroke.Parent then
                    TweenService:Create(stroke, TweenInfo.new(0.35), {Thickness = 1, Transparency = 0.65, Color = origColor}):Play()
                end
            end)
        end
    end
end

local function isHwidResetError(errStr)
    local low = string.lower(tostring(errStr or ""))
    return string.find(low, "hwid", 1, true) ~= nil or string.find(low, "reset", 1, true) ~= nil
end

local function forceKick(reason)
    local msg = tostring(reason or "Reset HWID failed - please reset HWID on the website")
    if LP then
        pcall(function() LP:Kick(msg) end)
    end
    task.wait(0.15)
    if LP and LP.Parent then
        pcall(function() game:Shutdown() end)
    end
end

local function handleAuthError(ui, errStr)
    local msg = tostring(errStr)
    if ui and ui.status then
        ui.status.Text, ui.status.TextColor3 = "Auth failed: " .. msg, WHITE
    end
    triggerExperience(ui, WHITE)
    if isHwidResetError(msg) then
        forceKick("Reset HWID failed - please reset HWID on the website (" .. msg .. ")")
        return true
    end
    return false
end

local function getHwid()
    local ok, id = pcall(function() return gethwid and gethwid() end)
    if ok and id then return tostring(id) end
    return game:GetService("RbxAnalyticsService"):GetClientId()
end

local function call(method, path, body, headers)
    if not req then return nil, "executor has no http request function" end
    local h = {["Content-Type"] = "application/json"}
    for k, v in pairs(headers or {}) do h[k] = v end
    local ok, res = pcall(req, {Url = API .. path, Method = method, Headers = h, Body = body and HttpService:JSONEncode(body) or nil})
    if not ok then return nil, tostring(res) end
    if not res or res.StatusCode ~= 200 then
        local msg = res and res.Body or "no response"
        pcall(function() msg = HttpService:JSONDecode(res.Body).detail or msg end)
        return nil, tostring(msg)
    end
    return HttpService:JSONDecode(res.Body)
end

local function new(class, props, parent)
    local o = Instance.new(class)
    for k, v in pairs(props) do o[k] = v end
    if parent then o.Parent = parent end
    return o
end

local function corner(o, r)
    new("UICorner", {CornerRadius = UDim.new(0, r or 6)}, o)
end

local function guiParent()
    local ok, h = pcall(function() return gethui and gethui() end)
    if ok and h then return h end
    local ok2, cg = pcall(function() return game:GetService("CoreGui") end)
    if ok2 and cg then return cg end
    return LP:WaitForChild("PlayerGui")
end

local PANEL_W, PANEL_H = 560, 340
local MINI_W, MINI_H = 560, 62

local function buildUI(title, onResetLogs)
    local parent = guiParent()
    local old = parent:FindFirstChild("HorlogeJoinerUI")
    if old then old:Destroy() end

    local sg = new("ScreenGui", {
        Name = "HorlogeJoinerUI",
        ResetOnSpawn = false,
        ZIndexBehavior = Enum.ZIndexBehavior.Sibling,
        DisplayOrder = 999
    })
    pcall(function() if syn and syn.protect_gui then syn.protect_gui(sg) end end)
    if not pcall(function() sg.Parent = parent end) then sg.Parent = LP:WaitForChild("PlayerGui") end

    local main = new("Frame", {
        Size = UDim2.fromOffset(PANEL_W, PANEL_H),
        Position = UDim2.new(0.5, -math.floor(PANEL_W / 2), 0.5, -math.floor(PANEL_H / 2)),
        BackgroundColor3 = BG_DARK,
        BorderSizePixel = 0,
        Active = true,
        Draggable = true
    }, sg)
    corner(main, 6)
    new("UIStroke", {Color = BORDER_COL, Transparency = 0.65, Thickness = 1}, main)

    local header = new("Frame", {
        Size = UDim2.new(1, 0, 0, 42),
        BackgroundColor3 = BG_PANEL,
        BorderSizePixel = 0
    }, main)
    corner(header, 6)
    new("Frame", {
        Size = UDim2.new(1, 0, 0, 1),
        Position = UDim2.new(0, 0, 1, -1),
        BackgroundColor3 = WHITE,
        BackgroundTransparency = 0.85,
        BorderSizePixel = 0
    }, header)

    new("TextLabel", {
        Size = UDim2.new(0, 220, 1, 0),
        Position = UDim2.fromOffset(14, 0),
        BackgroundTransparency = 1,
        Text = string.upper(title),
        Font = FONT_HEAVY,
        TextSize = 15,
        TextColor3 = WHITE,
        TextXAlignment = Enum.TextXAlignment.Left
    }, header)

    local tabLogsBtn = new("TextButton", {
        Size = UDim2.fromOffset(72, 26),
        Position = UDim2.new(1, -218, 0.5, -13),
        BackgroundColor3 = WHITE,
        Text = "LOGS",
        Font = FONT_BOLD,
        TextSize = 12,
        TextColor3 = BG_DARK,
        BorderSizePixel = 0,
        AutoButtonColor = true
    }, header)
    corner(tabLogsBtn, 4)

    local tabConfigBtn = new("TextButton", {
        Size = UDim2.fromOffset(78, 26),
        Position = UDim2.new(1, -140, 0.5, -13),
        BackgroundColor3 = BTN_DARK,
        Text = "CONFIG",
        Font = FONT_BOLD,
        TextSize = 12,
        TextColor3 = WHITE,
        BorderSizePixel = 0,
        AutoButtonColor = true
    }, header)
    corner(tabConfigBtn, 4)
    new("UIStroke", {Color = WHITE, Transparency = 0.7, Thickness = 1}, tabConfigBtn)

    local mini = new("TextButton", {
        Size = UDim2.fromOffset(30, 26),
        Position = UDim2.new(1, -44, 0.5, -13),
        BackgroundColor3 = BTN_DARK,
        Text = "-",
        TextColor3 = WHITE,
        Font = FONT_BOLD,
        TextSize = 17,
        BorderSizePixel = 0,
        AutoButtonColor = true
    }, header)
    corner(mini, 4)
    new("UIStroke", {Color = WHITE, Transparency = 0.7, Thickness = 1}, mini)

    local logsPage = new("Frame", {
        Size = UDim2.new(1, -24, 1, -54),
        Position = UDim2.fromOffset(12, 48),
        BackgroundTransparency = 1,
        Visible = true
    }, main)

    local status = new("TextLabel", {
        Size = UDim2.new(1, 0, 0, 18),
        Position = UDim2.fromOffset(0, 0),
        BackgroundTransparency = 1,
        Text = "Starting...",
        Font = FONT_MED,
        TextSize = 13,
        TextColor3 = WHITE,
        TextXAlignment = Enum.TextXAlignment.Left,
        TextTruncate = Enum.TextTruncate.AtEnd
    }, logsPage)

    local stats = new("TextLabel", {
        Size = UDim2.new(1, 0, 0, 16),
        Position = UDim2.fromOffset(0, 18),
        BackgroundTransparency = 1,
        Text = "",
        Font = FONT_REG,
        TextSize = 12,
        TextColor3 = GREY,
        TextXAlignment = Enum.TextXAlignment.Left,
        TextTruncate = Enum.TextTruncate.AtEnd
    }, logsPage)

    local button = new("TextButton", {
        Size = UDim2.new(1, -118, 0, 34),
        Position = UDim2.fromOffset(0, 40),
        BackgroundColor3 = WHITE,
        Text = "...",
        Font = FONT_BOLD,
        TextSize = 13,
        TextColor3 = BG_DARK,
        BorderSizePixel = 0,
        AutoButtonColor = true
    }, logsPage)
    corner(button, 5)

    local resetLogBtn = new("TextButton", {
        Size = UDim2.fromOffset(108, 34),
        Position = UDim2.new(1, -108, 0, 40),
        BackgroundColor3 = BTN_DARK,
        Text = "RESET LOG",
        Font = FONT_BOLD,
        TextSize = 12,
        TextColor3 = WHITE,
        BorderSizePixel = 0,
        AutoButtonColor = true
    }, logsPage)
    corner(resetLogBtn, 5)
    new("UIStroke", {Color = WHITE, Transparency = 0.55, Thickness = 1}, resetLogBtn)

    local list = new("ScrollingFrame", {
        Size = UDim2.new(1, 0, 1, -84),
        Position = UDim2.fromOffset(0, 82),
        BackgroundColor3 = BG_PANEL,
        BorderSizePixel = 0,
        ScrollBarThickness = 4,
        ScrollBarImageColor3 = WHITE,
        CanvasSize = UDim2.new(),
        AutomaticCanvasSize = Enum.AutomaticSize.Y
    }, logsPage)
    corner(list, 5)
    new("UIStroke", {Color = WHITE, Transparency = 0.82, Thickness = 1}, list)
    new("UIListLayout", {Padding = UDim.new(0, 5), SortOrder = Enum.SortOrder.LayoutOrder}, list)
    new("UIPadding", {PaddingTop = UDim.new(0, 6), PaddingBottom = UDim.new(0, 6), PaddingLeft = UDim.new(0, 6), PaddingRight = UDim.new(0, 10)}, list)

    local logEntries = {}

    local function clearLogsUI()
        local now = tick()
        local removedCount = 0
        local keptMinAge = nil
        local remaining = {}

        for _, entry in ipairs(logEntries) do
            if entry.frame and entry.frame.Parent then
                local age = now - entry.createdAt
                if age >= RESET_MIN_AGE then
                    entry.frame:Destroy()
                    removedCount = removedCount + 1
                else
                    local waitLeft = math.ceil(RESET_MIN_AGE - age)
                    if not keptMinAge or waitLeft < keptMinAge then
                        keptMinAge = waitLeft
                    end
                    table.insert(remaining, entry)
                end
            end
        end
        logEntries = remaining

        if removedCount > 0 and type(onResetLogs) == "function" then
            onResetLogs()
        end

        if removedCount > 0 and keptMinAge then
            status.Text = ("Cleared %d log(s) (>=10s). Next ready in %ds."):format(removedCount, keptMinAge)
            status.TextColor3 = GREY
        elseif removedCount > 0 then
            status.Text = ("Cleared %d log(s) (>=10s)."):format(removedCount)
            status.TextColor3 = GREY
        elseif keptMinAge then
            status.Text = ("Cannot reset yet: logs need 10s (ready in %ds)."):format(keptMinAge)
            status.TextColor3 = GREY
        else
            status.Text = "No logs to reset."
            status.TextColor3 = GREY
        end
    end

    resetLogBtn.MouseButton1Click:Connect(clearLogsUI)

    task.spawn(function()
        while sg.Parent do
            local now = tick()
            local alive = {}
            for _, entry in ipairs(logEntries) do
                if entry.frame and entry.frame.Parent then
                    local age = math.floor(now - entry.createdAt)
                    if entry.timerLabel then
                        entry.timerLabel.Text = tostring(age) .. "s"
                        entry.timerLabel.TextColor3 = (age >= RESET_MIN_AGE) and WHITE or GREY
                    end
                    table.insert(alive, entry)
                end
            end
            logEntries = alive
            task.wait(0.25)
        end
    end)

    local configPage = new("Frame", {
        Size = UDim2.new(1, -24, 1, -54),
        Position = UDim2.fromOffset(12, 48),
        BackgroundTransparency = 1,
        Visible = false
    }, main)

    local cfgBox = new("Frame", {
        Size = UDim2.new(1, 0, 1, 0),
        BackgroundColor3 = BG_PANEL,
        BorderSizePixel = 0
    }, configPage)
    corner(cfgBox, 5)
    new("UIStroke", {Color = WHITE, Transparency = 0.8, Thickness = 1}, cfgBox)

    new("TextLabel", {
        Size = UDim2.new(1, -24, 0, 22),
        Position = UDim2.fromOffset(12, 12),
        BackgroundTransparency = 1,
        Text = "ALARM",
        Font = FONT_BOLD,
        TextSize = 13,
        TextColor3 = WHITE,
        TextXAlignment = Enum.TextXAlignment.Left
    }, cfgBox)

    local alarmToggleBtn = new("TextButton", {
        Size = UDim2.fromOffset(150, 32),
        Position = UDim2.fromOffset(12, 40),
        BackgroundColor3 = configState.alarmEnabled and WHITE or BTN_DARK,
        Text = configState.alarmEnabled and "ALARM : ON" or "ALARM : OFF",
        Font = FONT_BOLD,
        TextSize = 12,
        TextColor3 = configState.alarmEnabled and BG_DARK or WHITE,
        BorderSizePixel = 0,
        AutoButtonColor = true
    }, cfgBox)
    corner(alarmToggleBtn, 4)
    new("UIStroke", {Color = WHITE, Transparency = 0.65, Thickness = 1}, alarmToggleBtn)

    new("TextLabel", {
        Size = UDim2.new(1, -24, 0, 20),
        Position = UDim2.fromOffset(12, 84),
        BackgroundTransparency = 1,
        Text = "SONG CODE",
        Font = FONT_MED,
        TextSize = 12,
        TextColor3 = GREY,
        TextXAlignment = Enum.TextXAlignment.Left,
        TextTruncate = Enum.TextTruncate.AtEnd
    }, cfgBox)

    local soundInput = new("TextBox", {
        Size = UDim2.new(1, -206, 0, 34),
        Position = UDim2.fromOffset(12, 108),
        BackgroundColor3 = BG_ROW,
        Text = "",
        PlaceholderText = "Enter song code...",
        PlaceholderColor3 = DIM_GREY,
        Font = FONT_MED,
        TextSize = 13,
        TextColor3 = WHITE,
        ClearTextOnFocus = true,
        BorderSizePixel = 0,
        TextXAlignment = Enum.TextXAlignment.Left
    }, cfgBox)
    corner(soundInput, 4)
    new("UIStroke", {Color = WHITE, Transparency = 0.65, Thickness = 1}, soundInput)
    new("UIPadding", {PaddingLeft = UDim.new(0, 8), PaddingRight = UDim.new(0, 8)}, soundInput)

    local applySoundBtn = new("TextButton", {
        Size = UDim2.fromOffset(88, 34),
        Position = UDim2.new(1, -186, 0, 108),
        BackgroundColor3 = WHITE,
        Text = "APPLY",
        Font = FONT_BOLD,
        TextSize = 12,
        TextColor3 = BG_DARK,
        BorderSizePixel = 0,
        AutoButtonColor = true
    }, cfgBox)
    corner(applySoundBtn, 4)

    local testSoundBtn = new("TextButton", {
        Size = UDim2.fromOffset(88, 34),
        Position = UDim2.new(1, -92, 0, 108),
        BackgroundColor3 = BTN_DARK,
        Text = "TEST SOUND",
        Font = FONT_BOLD,
        TextSize = 12,
        TextColor3 = WHITE,
        BorderSizePixel = 0,
        AutoButtonColor = true
    }, cfgBox)
    corner(testSoundBtn, 4)
    new("UIStroke", {Color = WHITE, Transparency = 0.65, Thickness = 1}, testSoundBtn)

    local cfgInfo = new("TextLabel", {
        Size = UDim2.new(1, -24, 0, 22),
        Position = UDim2.fromOffset(12, 152),
        BackgroundTransparency = 1,
        Text = configState.hasCustomCode and "Song code: Hidden (Custom)" or "Song code: Hidden (Default)",
        Font = FONT_REG,
        TextSize = 12,
        TextColor3 = GREY,
        TextXAlignment = Enum.TextXAlignment.Left,
        TextTruncate = Enum.TextTruncate.AtEnd
    }, cfgBox)

    local function syncAlarmBtn()
        alarmToggleBtn.BackgroundColor3 = configState.alarmEnabled and WHITE or BTN_DARK
        alarmToggleBtn.TextColor3 = configState.alarmEnabled and BG_DARK or WHITE
        alarmToggleBtn.Text = configState.alarmEnabled and "ALARM : ON" or "ALARM : OFF"
    end

    alarmToggleBtn.MouseButton1Click:Connect(function()
        configState.alarmEnabled = not configState.alarmEnabled
        syncAlarmBtn()
        saveLocalConfig()
    end)

    local function applySoundFromInput()
        local raw = tostring(soundInput.Text or ""):gsub("^%s+", ""):gsub("%s+$", "")
        if raw == "" then return end
        local normalized = normalizeSoundId(raw)
        configState.soundId = normalized
        configState.hasCustomCode = true
        soundInput.Text = ""
        alarmSound.SoundId = normalized
        cfgInfo.Text = "Song code: Hidden (Custom)"
        cfgInfo.TextColor3 = WHITE
        saveLocalConfig()
    end

    applySoundBtn.MouseButton1Click:Connect(applySoundFromInput)
    soundInput.FocusLost:Connect(function(enterPressed)
        if enterPressed then
            applySoundFromInput()
        end
    end)
    testSoundBtn.MouseButton1Click:Connect(function()
        if tostring(soundInput.Text or ""):gsub("%s+", "") ~= "" then
            applySoundFromInput()
        end
        playAlarm(true)
    end)

    local activeTab = "logs"
    local function setTab(tabName)
        activeTab = tabName
        local isLogs = (tabName == "logs")
        logsPage.Visible = isLogs
        configPage.Visible = not isLogs

        tabLogsBtn.BackgroundColor3 = isLogs and WHITE or BTN_DARK
        tabLogsBtn.TextColor3 = isLogs and BG_DARK or WHITE

        tabConfigBtn.BackgroundColor3 = (not isLogs) and WHITE or BTN_DARK
        tabConfigBtn.TextColor3 = (not isLogs) and BG_DARK or WHITE
    end

    tabLogsBtn.MouseButton1Click:Connect(function() setTab("logs") end)
    tabConfigBtn.MouseButton1Click:Connect(function() setTab("config") end)

    local minimized = false
    mini.MouseButton1Click:Connect(function()
        minimized = not minimized
        if minimized then
            logsPage.Visible = false
            configPage.Visible = false
            tabLogsBtn.Visible = false
            tabConfigBtn.Visible = false
            main.Size = UDim2.fromOffset(MINI_W, MINI_H)
            mini.Text = "+"
        else
            tabLogsBtn.Visible = true
            tabConfigBtn.Visible = true
            main.Size = UDim2.fromOffset(PANEL_W, PANEL_H)
            mini.Text = "-"
            setTab(activeTab)
        end
    end)

    return {
        main = main,
        status = status,
        stats = stats,
        button = button,
        list = list,
        logEntries = logEntries,
        clearLogsUI = clearLogsUI
    }
end

local imgCache = {}
local getasset = getcustomasset or getsynasset
local function webImage(url)
    if not url or not getasset or not writefile or not req then return nil end
    if imgCache[url] ~= nil then return imgCache[url] or nil end
    imgCache[url] = false
    local ok, res = pcall(req, {Url = url, Method = "GET", Headers = {["Accept"] = "image/png"}})
    if ok and res and res.StatusCode == 200 and res.Body then
        pcall(function() if makefolder and not (isfolder and isfolder("horloge")) then makefolder("horloge") end end)
        local path = "horloge/" .. HttpService:GenerateGUID(false) .. ".png"
        local ok2, asset = pcall(function() writefile(path, res.Body); return getasset(path) end)
        if ok2 and asset then imgCache[url] = asset; return asset end
    end
    return nil
end

local function brainrotPic(parent, name, url)
    local box = new("Frame", {
        Size = UDim2.fromOffset(36, 36),
        Position = UDim2.fromOffset(5, 5),
        BackgroundColor3 = BG_DARK,
        BorderSizePixel = 0
    }, parent)
    corner(box, 5)
    new("UIStroke", {Color = WHITE, Transparency = 0.82, Thickness = 1}, box)

    task.spawn(function()
        if not url or url == "" then return end
        local asset = webImage(url)
        if asset then
            new("ImageLabel", {
                Size = UDim2.fromScale(1, 1),
                BackgroundTransparency = 1,
                Image = asset,
                ScaleType = Enum.ScaleType.Fit
            }, box)
        end
    end)
end

local rowOrder = 0
local function addRow(ui, text, color, btnText, onClick, name, image, playAlertOnAdd)
    rowOrder = rowOrder - 1
    local createdAt = tick()
    local row = new("Frame", {
        Size = UDim2.new(1, 0, 0, 46),
        BackgroundColor3 = BG_ROW,
        BorderSizePixel = 0,
        LayoutOrder = rowOrder
    }, ui.list)
    corner(row, 5)
    new("UIStroke", {Color = WHITE, Transparency = 0.88, Thickness = 1}, row)

    if name then brainrotPic(row, name, image) end

    local rightOffset = btnText and -126 or -62
    new("TextLabel", {
        Size = UDim2.new(1, rightOffset - 46, 1, 0),
        Position = UDim2.fromOffset(50, 0),
        BackgroundTransparency = 1,
        Text = text,
        Font = FONT_MED,
        TextSize = 13,
        TextColor3 = color or WHITE,
        TextXAlignment = Enum.TextXAlignment.Left,
        TextTruncate = Enum.TextTruncate.AtEnd
    }, row)

    local timerX = btnText and -120 or -54
    local timerLabel = new("TextLabel", {
        Size = UDim2.fromOffset(42, 24),
        Position = UDim2.new(1, timerX, 0.5, -12),
        BackgroundTransparency = 1,
        Text = "0s",
        Font = FONT_BOLD,
        TextSize = 12,
        TextColor3 = GREY,
        TextXAlignment = Enum.TextXAlignment.Right
    }, row)

    if btnText then
        local b = new("TextButton", {
            Size = UDim2.fromOffset(68, 26),
            Position = UDim2.new(1, -76, 0.5, -13),
            BackgroundColor3 = WHITE,
            Text = btnText,
            Font = FONT_BOLD,
            TextSize = 12,
            TextColor3 = BG_DARK,
            BorderSizePixel = 0
        }, row)
        corner(b, 4)
        b.MouseButton1Click:Connect(onClick)
    end

    if ui.logEntries then
        table.insert(ui.logEntries, {
            frame = row,
            timerLabel = timerLabel,
            createdAt = createdAt
        })
    end

    if playAlertOnAdd then
        playAlarm(false)
    end

    local rows = {}
    for _, c in ipairs(ui.list:GetChildren()) do
        if c:IsA("Frame") then table.insert(rows, c) end
    end
    if #rows > 50 then
        table.sort(rows, function(a, b) return a.LayoutOrder > b.LayoutOrder end)
        local oldest = rows[1]
        if ui.logEntries then
            for i = #ui.logEntries, 1, -1 do
                if ui.logEntries[i].frame == oldest then
                    table.remove(ui.logEntries, i)
                end
            end
        end
        oldest:Destroy()
    end
end

-- =========================================================================
-- SCANNER BASÉ SUR SYNCHRONIZER + GC + ANIMALPODIUMS (SANS OVERHEAD)
-- =========================================================================
local MPS_SUFFIX = { K = 1e3, M = 1e6, B = 1e9, T = 1e12, Q = 1e15 }
local BLOCKING_MACHINES = { Fuse = true, Duel = true, Trade = true, Crafting = true }

local _syncCached = nil
local _gcChannels = nil
local _gcLastScan = 0

local function getSynchronizer()
    if _syncCached then return _syncCached end
    local ok, mod = pcall(function()
        local pkgs = ReplicatedStorage:FindFirstChild("Packages")
        local syncInst = pkgs and pkgs:FindFirstChild("Synchronizer")
        if not syncInst then return nil end
        return require(syncInst)
    end)
    if ok and type(mod) == "table" then
        _syncCached = mod
        return mod
    end
    return nil
end

local function readChannelKey(channel, key)
    if type(channel) ~= "table" then return nil end
    local ok, val = pcall(function()
        local ct = rawget(channel, "CacheTable")
        if type(ct) == "table" and rawget(ct, key) ~= nil then
            return rawget(ct, key)
        end
        local d = rawget(channel, "Data")
        if type(d) == "table" and rawget(d, key) ~= nil then
            return rawget(d, key)
        end
        return rawget(channel, key)
    end)
    return ok and val or nil
end

local function scanGcChannels(plotNames)
    if type(getgc) ~= "function" then return nil end
    local found = {}
    local ok, gcList = pcall(function()
        if type(filtergc) == "function" then
            return filtergc("table", { Keys = { "CacheTable" } }, true)
        end
        return getgc(true)
    end)
    if not ok or type(gcList) ~= "table" then return nil end

    for _, item in ipairs(gcList) do
        if type(item) == "table" then
            local ct = rawget(item, "CacheTable")
            if type(ct) == "table" then
                for k, v in pairs(ct) do
                    if type(k) == "string" and plotNames[k] and type(v) == "table" then
                        found[k] = v
                    elseif type(v) == "table" and type(v.Name) == "string" and plotNames[v.Name] then
                        found[v.Name] = v
                    end
                end
            end
        end
    end
    return next(found) and found or nil
end

local function getAllChannels(plotsFolder)
    local sync = getSynchronizer()
    if sync and type(sync.GetAllChannels) == "function" then
        local ok, chans = pcall(function() return sync:GetAllChannels() end)
        if ok and type(chans) == "table" and next(chans) then
            return chans
        end
    end

    local plotNames = {}
    for _, p in ipairs(plotsFolder:GetChildren()) do
        plotNames[p.Name] = true
    end

    local now = tick()
    if not _gcChannels or (now - _gcLastScan) >= 1.5 then
        _gcLastScan = now
        local scanned = scanGcChannels(plotNames)
        if scanned then
            _gcChannels = scanned
        end
    end
    return _gcChannels or {}
end

local function resolveChannelForPlot(plot, channels)
    if type(channels) == "table" then
        local direct = rawget(channels, plot.Name)
        if type(direct) == "table" then
            return direct
        end
        for _, ch in pairs(channels) do
            if type(ch) == "table" then
                local pObj = rawget(ch, "Plot") or rawget(ch, "Base")
                if pObj == plot or rawget(ch, "Name") == plot.Name then
                    return ch
                end
            end
        end
    end

    local sync = getSynchronizer()
    if sync and type(sync.Get) == "function" then
        local ok, ch = pcall(function() return sync:Get(plot.Name) end)
        if ok and type(ch) == "table" then
            return ch
        end
    end
    return nil
end

local function isOwnBase(owner)
    if not owner or not LP then return false end
    if typeof(owner) == "Instance" and owner:IsA("Player") then
        return owner.UserId == LP.UserId
    elseif type(owner) == "number" then
        return owner == LP.UserId
    elseif type(owner) == "table" and owner.UserId then
        return tonumber(owner.UserId) == LP.UserId
    elseif type(owner) == "string" then
        local lo = string.lower(owner)
        return lo == string.lower(LP.Name) or lo == string.lower(LP.DisplayName or "")
    end
    return false
end

local function isOwnerPresent(owner)
    if not owner then return false end
    if typeof(owner) == "Instance" and owner:IsA("Player") then
        return owner.Parent == Players
    elseif type(owner) == "number" then
        return Players:GetPlayerByUserId(owner) ~= nil
    elseif type(owner) == "table" and owner.UserId then
        return Players:GetPlayerByUserId(tonumber(owner.UserId)) ~= nil
    elseif type(owner) == "string" then
        if Players:FindFirstChild(owner) then return true end
        local lo = string.lower(owner)
        for _, plr in ipairs(Players:GetPlayers()) do
            if string.lower(plr.Name) == lo or string.lower(plr.DisplayName or "") == lo then
                return true
            end
        end
    end
    return false
end

local function isBlockedByMachine(animalData)
    local m = type(animalData) == "table" and animalData.Machine
    return type(m) == "table" and BLOCKING_MACHINES[m.Type] == true
end

local function formatRate(num)
    if type(num) ~= "number" or num <= 0 then
        return "0/s"
    end
    if num >= 1e15 then return string.format("%.2fQ/s", num / 1e15) end
    if num >= 1e12 then return string.format("%.2fT/s", num / 1e12) end
    if num >= 1e9  then return string.format("%.2fB/s", num / 1e9) end
    if num >= 1e6  then return string.format("%.2fM/s", num / 1e6) end
    if num >= 1e3  then return string.format("%.1fK/s", num / 1e3) end
    return tostring(math.floor(num)) .. "/s"
end

local function parseWorldMPS(plot, slot)
    local podiums = plot and plot:FindFirstChild("AnimalPodiums")
    local podium = podiums and podiums:FindFirstChild(tostring(slot))
    if not podium then return 0, "" end

    local bestNum = 0
    local bestRaw = ""

    local function walk(node)
        for _, child in ipairs(node:GetChildren()) do
            if child:IsA("TextLabel") or child:IsA("TextButton") then
                local raw = tostring(child.Text or "")
                local numStr, suf = string.match(raw, "%$%s*([%d%.]+)%s*([KMBTQ]?)%s*/s")
                if not numStr then
                    numStr, suf = string.match(raw, "([%d%.]+)%s*([KMBTQ]?)%s*/s")
                end
                local n = tonumber(numStr)
                if n then
                    local total = n * (MPS_SUFFIX[string.upper(suf or "")] or 1)
                    if total > bestNum then
                        bestNum = total
                        bestRaw = raw:gsub("^%s+", ""):gsub("%s+$", "")
                    end
                end
            end
            walk(child)
        end
    end

    walk(podium)
    return bestNum, bestRaw
end

local function getPetModelFromPodium(plot, slot)
    local podiums = plot and plot:FindFirstChild("AnimalPodiums")
    local podium = podiums and podiums:FindFirstChild(tostring(slot))
    if not podium then return nil end

    local ignored = { Claim = true, Base = true, Decorations = true }
    local function findModel(parent)
        for _, child in ipairs(parent:GetChildren()) do
            if child:IsA("Model") and not ignored[child.Name] and child:FindFirstChildWhichIsA("MeshPart", true) then
                return child
            end
            local found = findModel(child)
            if found then return found end
        end
        return nil
    end

    return findModel(podium) or podium
end

local function resolveMutationText(animalData)
    if type(animalData) ~= "table" then return "Normal" end
    local mut = animalData.Mutation or animalData.Mut
    if type(mut) == "table" then
        mut = mut.Name or mut.Type or mut.Id
    end
    local s = tostring(mut or "Normal"):gsub("^%s+", ""):gsub("%s+$", "")
    return s ~= "" and s or "Normal"
end

local function resolveAnimalName(animalData, modelInst)
    if type(animalData) == "table" and animalData.Index and tostring(animalData.Index) ~= "" then
        return tostring(animalData.Index)
    end
    if modelInst and modelInst:IsA("Model") and modelInst.Name ~= "" then
        return tostring(modelInst.Name)
    end
    return ""
end

local function scan()
    local found, seen = {}, {}
    local plotsFolder = workspace:FindFirstChild("Plots")
    if not plotsFolder then return found end

    local channels = getAllChannels(plotsFolder)

    for _, plot in ipairs(plotsFolder:GetChildren()) do
        local channel = resolveChannelForPlot(plot, channels)
        if channel then
            local owner = readChannelKey(channel, "Owner")
            if not isOwnBase(owner) and isOwnerPresent(owner) then
                local animalList = readChannelKey(channel, "AnimalList")
                if type(animalList) == "table" then
                    for slot, animalData in pairs(animalList) do
                        if type(animalData) == "table" and not isBlockedByMachine(animalData) then
                            local slotKey = plot.Name .. "_" .. tostring(slot)
                            if not seen[slotKey] then
                                local modelInst = getPetModelFromPodium(plot, slot)
                                local name = resolveAnimalName(animalData, modelInst)
                                if name ~= "" then
                                    seen[slotKey] = true
                                    local mut = resolveMutationText(animalData)
                                    local genNum, rawRate = parseWorldMPS(plot, slot)

                                    if genNum <= 0 and type(animalData.Generation) == "number" then
                                        genNum = animalData.Generation
                                    elseif genNum <= 0 and type(animalData.Rate) == "number" then
                                        genNum = animalData.Rate
                                    end

                                    local genText = (rawRate ~= "" and rawRate) or formatRate(genNum)
                                    table.insert(found, {
                                        name = name,
                                        mutation = mut,
                                        generation = genText,
                                        mps = genNum,
                                        plot = plot.Name,
                                        slot = tostring(slot)
                                    })
                                end
                            end
                        end
                    end
                end
            end
        end
    end

    table.sort(found, function(a, b)
        if (a.mps or 0) ~= (b.mps or 0) then
            return (a.mps or 0) > (b.mps or 0)
        end
        return tostring(a.name) < tostring(b.name)
    end)

    return found
end

local function deepScan()
    local t0, last, stable, all = tick(), -1, tick(), {}
    repeat
        all = scan()
        if #all ~= last then last, stable = #all, tick() end
        task.wait(0.35)
    until tick() - t0 >= 4.5 or (tick() - t0 >= 1.2 and tick() - stable >= 0.9)
    return all, tick() - t0
end
'''

CLIENT = COMMON + r'''
local KEY = (getgenv and getgenv().script_key) or script_key
local HWID = getHwid()
local seen = {}
local ui = buildUI("Horloge Joiner", function()
    seen = {}
end)

local auth, err = call("POST", "/script/auth", {key = KEY, hwid = HWID})
if not auth then
    ui.button.Text = "Get a slot on the website"
    handleAuthError(ui, err)
    return
end
triggerExperience(ui, WHITE)
local autoJoin = auth.auto_join
ui.status.Text, ui.status.TextColor3 = "Connected as " .. auth.username .. " - waiting for logs...", WHITE
ui.stats.Text = "Divisions: " .. table.concat(auth.divisions, ", ")

local function refreshBtn()
    ui.button.Text = autoJoin and "AUTO JOIN: ON" or "AUTO JOIN: OFF"
    ui.button.BackgroundColor3 = autoJoin and WHITE or BTN_DARK
    ui.button.TextColor3 = autoJoin and BG_DARK or WHITE
end
refreshBtn()
ui.button.MouseButton1Click:Connect(function()
    local r = call("POST", "/script/settings", {key = KEY, hwid = HWID, auto_join = not autoJoin})
    if r then autoJoin = r.auto_join; refreshBtn() end
end)

local joiningUntil = 0
local function join(log)
    if tick() < joiningUntil then return end
    joiningUntil = tick() + 8
    ui.status.Text, ui.status.TextColor3 = ("Joining %s [%s] %s..."):format(log.name, log.mutation, log.value_text), WHITE
    launchTarget(log.place_id, log.job_id)
end
TeleportService.TeleportInitFailed:Connect(function(_, result)
    joiningUntil = 0
    ui.status.Text, ui.status.TextColor3 = "Join failed (" .. tostring(result) .. ") - waiting next log", GREY
end)

if auth.self_bot then
    task.spawn(function()
        local found = scan()
        if #found > 0 then call("POST", "/script/report", {key = KEY, hwid = HWID, job_id = game.JobId, place_id = game.PlaceId, players = #Players:GetPlayers(), brainrots = found}) end
    end)
end

local TIER_COLORS = {
    og = Color3.fromRGB(255, 255, 255),
    peak = Color3.fromRGB(230, 230, 235),
    high = Color3.fromRGB(195, 195, 205),
    mid = Color3.fromRGB(160, 160, 170)
}
local since = auth.server_time
while true do
    local data = call("POST", "/script/poll", {key = KEY, hwid = HWID, since = since})
    if data then
        since = data.server_time
        local best
        for _, log in ipairs(data.logs) do
            if not seen[log.id] and log.job_id ~= game.JobId then
                seen[log.id] = true
                addRow(
                    ui,
                    ("%s [%s] %s"):format(log.name, log.mutation, log.value_text),
                    TIER_COLORS[log.tier] or WHITE,
                    "JOIN",
                    function() joiningUntil = 0; join(log) end,
                    log.name,
                    log.image,
                    true
                )
                if not best then best = log end
            end
        end
        if best and autoJoin then join(best) end
    end
    task.wait(1)
end
'''

OWNER_SELFBOT = COMMON + r'''
local KEY = (getgenv and getgenv().script_key) or script_key
local HWID = getHwid()
local ui = buildUI("Horloge Self Bot")
local st, err = call("POST", "/script/selfbot/status", {key = KEY, hwid = HWID})
if not st then
    handleAuthError(ui, err)
    return
end
triggerExperience(ui, WHITE)
local enabled, running = st.enabled, false
local function setStatus(t, c) ui.status.Text, ui.status.TextColor3 = t, c or GREY end
local function setStats(s) ui.stats.Text = ("Servers scanned: %d  |  Brainrots shared: %d"):format(s.runs or 0, s.logged or 0) end
local function refreshBtn()
    ui.button.Text = enabled and "STOP SELF BOT" or "START SELF BOT"
    ui.button.BackgroundColor3 = enabled and BTN_DARK or WHITE
    ui.button.TextColor3 = enabled and WHITE or BG_DARK
end
setStats(st)
refreshBtn()

local cycle
cycle = function()
    if running then return end
    running = true
    while enabled do
        local tickStart = tick()
        setStatus("Scanning server " .. string.sub(game.JobId, 1, 8) .. "...", WHITE)
        local found, took = deepScan()
        local r, e = call("POST", "/script/report", {key = KEY, hwid = HWID, job_id = game.JobId, place_id = game.PlaceId, players = #Players:GetPlayers(), brainrots = found, selfbot = true})
        for _, b in ipairs(found) do
            addRow(ui, ("%s [%s] %s"):format(b.name, b.mutation, b.generation), WHITE, nil, nil, b.name, nil, #found > 0)
        end
        if r then
            setStats(r)
            setStatus(("%d brainrots scanned, %d shared in %.1fs (1s loop)"):format(#found, r.inserted, took), WHITE)
        else
            setStatus("Report failed: " .. tostring(e), GREY)
        end
        local s2 = call("POST", "/script/selfbot/status", {key = KEY, hwid = HWID})
        if s2 then enabled = s2.enabled end
        if not enabled then break end
        local elapsed = tick() - tickStart
        if elapsed < 1 then
            task.wait(1 - elapsed)
        else
            task.wait(1)
        end
    end
    running = false
    setStatus("Self bot stopped. Press START to run.", GREY)
    refreshBtn()
end

ui.button.MouseButton1Click:Connect(function()
    local r = call("POST", "/script/selfbot/set", {key = KEY, hwid = HWID, enabled = not enabled})
    if r then
        enabled = r.enabled
        refreshBtn()
        if enabled then task.spawn(cycle) end
    end
end)

if enabled then
    task.spawn(cycle)
else
    setStatus("Self bot stopped. Press START to run.", GREY)
end
'''

BOT = COMMON + r'''
local TOKEN = "__BOT_TOKEN__"
local ui = buildUI("Horloge Bot")
while true do
    local tickStart = tick()
    ui.status.Text = "Scanning..."
    local found, took = deepScan()
    local r = call("POST", "/logs/ingest", {job_id = game.JobId, place_id = game.PlaceId, players = #Players:GetPlayers(), brainrots = found}, {["X-Bot-Token"] = TOKEN})
    ui.status.Text = ("%d scanned, %d shared in %.1fs (1s loop)"):format(#found, r and r.inserted or 0, took)
    local elapsed = tick() - tickStart
    if elapsed < 1 then
        task.wait(1 - elapsed)
    else
        task.wait(1)
    end
end
'''


def render(template: str, api: str, bot_token: str = "") -> str:
    return template.replace("__API__", api).replace("__BOT_TOKEN__", bot_token)