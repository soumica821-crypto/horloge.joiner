import importlib.util
from pathlib import Path

def _load_brainrot_module():
    candidates = [
        Path(__file__).resolve().parent / "brainrot.py",
        Path(__file__).resolve().parent.parent / "brainrot.py",
        Path.cwd() / "brainrot.py",
        Path.cwd() / "backend" / "brainrot.py",
    ]
    for path in candidates:
        if path.is_file():
            spec = importlib.util.spec_from_file_location("brainrot", str(path))
            if spec and spec.loader:
                mod = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(mod)
                return mod
    raise ModuleNotFoundError(f"brainrot.py introuvable dans : {[str(p) for p in candidates]}")

_br_mod = _load_brainrot_module()
BRAINROTS = _br_mod.BRAINROTS
BY_NAME = _br_mod.BY_NAME

COMMON = r'''
if not game:IsLoaded() then game.Loaded:Wait() end
local HttpService = game:GetService("HttpService")
local TeleportService = game:GetService("TeleportService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local TweenService = game:GetService("TweenService")
local SoundService = game:GetService("SoundService")
local LP = Players.LocalPlayer
local req = (syn and syn.request) or http_request or request or (http and http.request) or (fluxus and fluxus.request) or (krnl and krnl.request)
local qot = queue_on_teleport or (syn and syn.queue_on_teleport) or (fluxus and fluxus.queue_on_teleport) or (krnl and krnl.queue_on_teleport)
local API = "__API__"
local BRAINROT_CATALOG = {__BRAINROT_CATALOG__}
local BRAINROT_META = {__BRAINROT_META__}

local BG_DARK = Color3.fromRGB(9, 9, 11)
local BG_PANEL = Color3.fromRGB(18, 18, 22)
local BG_ROW = Color3.fromRGB(26, 26, 31)
local BORDER_COL = Color3.fromRGB(255, 255, 255)
local WHITE = Color3.fromRGB(255, 255, 255)
local GREY = Color3.fromRGB(165, 165, 175)
local DIM_GREY = Color3.fromRGB(95, 95, 105)
local BTN_DARK = Color3.fromRGB(36, 36, 44)

local DEFAULT_SOUND_ID = "rbxassetid://9125402735"
local CONFIG_FILE = "horloge_config.json"
local ALARM_DURATION = 6

local configState = {
    alarmEnabled = true,
    soundId = DEFAULT_SOUND_ID,
    hasCustomCode = false,
    minValue = 0,
    brainrotModes = {} -- [lowerName] = "wl" | "bl"
}

local knownBrainrots = {}
local knownSet = {}
local function registerBrainrot(name)
    local raw = tostring(name or ""):gsub("^%s+", ""):gsub("%s+$", "")
    if raw == "" then return end
    local low = string.lower(raw)
    if not knownSet[low] then
        knownSet[low] = true
        table.insert(knownBrainrots, raw)
    end
end

for _, n in ipairs(BRAINROT_CATALOG) do
    registerBrainrot(n)
end
pcall(function()
    for _, a in ipairs(ReplicatedStorage.Models.Animals:GetChildren()) do
        registerBrainrot(a.Name)
    end
end)

local function normalizeBrainrotName(name)
    local s = tostring(name or ""):gsub("^%s+", ""):gsub("%s+$", "")
    return string.lower(s)
end

local function parseShortNumber(raw)
    local s = string.lower(tostring(raw or ""):gsub("%s+", ""):gsub(",", "."))
    if s == "" then return nil end
    local numPart, suffix = string.match(s, "^([%d%.]+)([a-z]*)$")
    local n = tonumber(numPart)
    if not n then return nil end
    local mult = 1
    if suffix == "k" then
        mult = 1e3
    elseif suffix == "m" then
        mult = 1e6
    elseif suffix == "b" then
        mult = 1e9
    elseif suffix == "t" then
        mult = 1e12
    elseif suffix == "qd" or suffix == "q" then
        mult = 1e15
    elseif suffix ~= "" then
        return nil
    end
    return math.floor(n * mult + 0.5)
end

local function parseValueFromText(valText)
    local s = tostring(valText or "")
    local token = string.match(s, "([%d%.,]+%s*[kKmMbBtTqQdD]*)")
    if not token then return 0 end
    return parseShortNumber(token) or 0
end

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
            hasCustomCode = configState.hasCustomCode,
            minValue = configState.minValue or 0,
            brainrotModes = configState.brainrotModes or {}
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
            if type(decoded.minValue) == "number" and decoded.minValue >= 0 then
                configState.minValue = math.floor(decoded.minValue)
            end
            if type(decoded.brainrotModes) == "table" then
                local clean = {}
                for k, v in pairs(decoded.brainrotModes) do
                    if v == "wl" or v == "bl" then
                        local norm = normalizeBrainrotName(k)
                        clean[norm] = v
                        registerBrainrot(k)
                    end
                end
                configState.brainrotModes = clean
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

local function hasAnyWhitelist()
    for _, mode in pairs(configState.brainrotModes or {}) do
        if mode == "wl" then
            return true
        end
    end
    return false
end

local function shouldShowLog(log)
    if not log then return true end
    if log.name then registerBrainrot(log.name) end
    local key = normalizeBrainrotName(log.name)
    local mode = configState.brainrotModes and configState.brainrotModes[key]

    if mode == "bl" then
        return false
    end

    if hasAnyWhitelist() and mode ~= "wl" then
        return false
    end

    local minVal = tonumber(configState.minValue) or 0
    if minVal > 0 then
        local meta = BRAINROT_META[key]
        local logVal = tonumber(log.numeric_value) or parseValueFromText(log.value_text)
        if logVal == 0 and meta and meta.income then
            logVal = tonumber(meta.income) or 0
        end
        if logVal < minVal then
            return false
        end
    end

    return true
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
        Size = UDim2.new(0, 195, 1, 0),
        Position = UDim2.fromOffset(14, 0),
        BackgroundTransparency = 1,
        Text = string.upper(title),
        Font = Enum.Font.GothamBlack,
        TextSize = 14,
        TextColor3 = WHITE,
        TextXAlignment = Enum.TextXAlignment.Left
    }, header)

    local tabLogsBtn = new("TextButton", {
        Size = UDim2.fromOffset(64, 26),
        Position = UDim2.new(1, -284, 0.5, -13),
        BackgroundColor3 = WHITE,
        Text = "LOGS",
        Font = Enum.Font.GothamBold,
        TextSize = 11,
        TextColor3 = BG_DARK,
        BorderSizePixel = 0,
        AutoButtonColor = true
    }, header)
    corner(tabLogsBtn, 4)

    local tabFilterBtn = new("TextButton", {
        Size = UDim2.fromOffset(74, 26),
        Position = UDim2.new(1, -214, 0.5, -13),
        BackgroundColor3 = BTN_DARK,
        Text = "WL / BL",
        Font = Enum.Font.GothamBold,
        TextSize = 11,
        TextColor3 = WHITE,
        BorderSizePixel = 0,
        AutoButtonColor = true
    }, header)
    corner(tabFilterBtn, 4)
    new("UIStroke", {Color = WHITE, Transparency = 0.7, Thickness = 1}, tabFilterBtn)

    local tabConfigBtn = new("TextButton", {
        Size = UDim2.fromOffset(78, 26),
        Position = UDim2.new(1, -134, 0.5, -13),
        BackgroundColor3 = BTN_DARK,
        Text = "CONFIG",
        Font = Enum.Font.GothamBold,
        TextSize = 11,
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
        Font = Enum.Font.GothamBold,
        TextSize = 16,
        BorderSizePixel = 0,
        AutoButtonColor = true
    }, header)
    corner(mini, 4)
    new("UIStroke", {Color = WHITE, Transparency = 0.7, Thickness = 1}, mini)

    -- PAGE LOGS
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
        Font = Enum.Font.GothamMedium,
        TextSize = 12,
        TextColor3 = WHITE,
        TextXAlignment = Enum.TextXAlignment.Left,
        TextTruncate = Enum.TextTruncate.AtEnd
    }, logsPage)

    local stats = new("TextLabel", {
        Size = UDim2.new(1, 0, 0, 16),
        Position = UDim2.fromOffset(0, 18),
        BackgroundTransparency = 1,
        Text = "",
        Font = Enum.Font.Gotham,
        TextSize = 11,
        TextColor3 = GREY,
        TextXAlignment = Enum.TextXAlignment.Left,
        TextTruncate = Enum.TextTruncate.AtEnd
    }, logsPage)

    local button = new("TextButton", {
        Size = UDim2.new(1, -118, 0, 34),
        Position = UDim2.fromOffset(0, 40),
        BackgroundColor3 = WHITE,
        Text = "...",
        Font = Enum.Font.GothamBold,
        TextSize = 12,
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
        Font = Enum.Font.GothamBold,
        TextSize = 11,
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

    local function clearLogsUI()
        for _, child in ipairs(list:GetChildren()) do
            if child:IsA("Frame") then
                child:Destroy()
            end
        end
        list.CanvasPosition = Vector2.zero
        if type(onResetLogs) == "function" then
            onResetLogs()
        end
        status.Text = "Logs cleared."
        status.TextColor3 = GREY
    end

    resetLogBtn.MouseButton1Click:Connect(clearLogsUI)

    -- PAGE WL / BL BRAINROTS (LISTE COMPLETE DE BRAINROT.PY + RECHERCHE / AJOUT)
    local filterPage = new("Frame", {
        Size = UDim2.new(1, -24, 1, -54),
        Position = UDim2.fromOffset(12, 48),
        BackgroundTransparency = 1,
        Visible = false
    }, main)

    local filterBox = new("Frame", {
        Size = UDim2.new(1, 0, 1, 0),
        BackgroundColor3 = BG_PANEL,
        BorderSizePixel = 0
    }, filterPage)
    corner(filterBox, 5)
    new("UIStroke", {Color = WHITE, Transparency = 0.8, Thickness = 1}, filterBox)

    local brInput = new("TextBox", {
        Size = UDim2.new(1, -116, 0, 30),
        Position = UDim2.fromOffset(10, 8),
        BackgroundColor3 = BG_ROW,
        Text = "",
        PlaceholderText = "Search or add brainrot...",
        PlaceholderColor3 = DIM_GREY,
        Font = Enum.Font.GothamMedium,
        TextSize = 11,
        TextColor3 = WHITE,
        ClearTextOnFocus = false,
        BorderSizePixel = 0,
        TextXAlignment = Enum.TextXAlignment.Left
    }, filterBox)
    corner(brInput, 4)
    new("UIStroke", {Color = WHITE, Transparency = 0.65, Thickness = 1}, brInput)
    new("UIPadding", {PaddingLeft = UDim.new(0, 8), PaddingRight = UDim.new(0, 8)}, brInput)

    local addCustomBtn = new("TextButton", {
        Size = UDim2.fromOffset(98, 30),
        Position = UDim2.new(1, -108, 0, 8),
        BackgroundColor3 = BTN_DARK,
        Text = "+ ADD CUSTOM",
        Font = Enum.Font.GothamBold,
        TextSize = 10,
        TextColor3 = WHITE,
        BorderSizePixel = 0,
        AutoButtonColor = true
    }, filterBox)
    corner(addCustomBtn, 4)
    new("UIStroke", {Color = WHITE, Transparency = 0.65, Thickness = 1}, addCustomBtn)

    local filterList = new("ScrollingFrame", {
        Size = UDim2.new(1, -20, 1, -48),
        Position = UDim2.fromOffset(10, 42),
        BackgroundColor3 = BG_DARK,
        BorderSizePixel = 0,
        ScrollBarThickness = 4,
        ScrollBarImageColor3 = WHITE,
        CanvasSize = UDim2.new(),
        AutomaticCanvasSize = Enum.AutomaticSize.Y
    }, filterPage)
    corner(filterList, 4)
    new("UIStroke", {Color = WHITE, Transparency = 0.85, Thickness = 1}, filterList)
    new("UIListLayout", {Padding = UDim.new(0, 4), SortOrder = Enum.SortOrder.LayoutOrder}, filterList)
    new("UIPadding", {PaddingTop = UDim.new(0, 5), PaddingBottom = UDim.new(0, 5), PaddingLeft = UDim.new(0, 5), PaddingRight = UDim.new(0, 8)}, filterList)

    local refreshFilterList
    refreshFilterList = function()
        for _, child in ipairs(filterList:GetChildren()) do
            if child:IsA("Frame") then
                child:Destroy()
            end
        end

        local query = string.lower((tostring(brInput.Text or ""):gsub("^%s+", ""):gsub("%s+$", "")))
        local names = {}
        local seen = {}
        for _, n in ipairs(knownBrainrots) do
            local low = string.lower(n)
            if not seen[low] then
                seen[low] = true
                if query == "" or string.find(low, query, 1, true) then
                    table.insert(names, n)
                end
            end
        end
        for k, mode in pairs(configState.brainrotModes or {}) do
            if (mode == "wl" or mode == "bl") and not seen[k] then
                seen[k] = true
                if query == "" or string.find(k, query, 1, true) then
                    table.insert(names, k)
                end
            end
        end

        table.sort(names, function(a, b) return string.lower(a) < string.lower(b) end)

        for idx, displayName in ipairs(names) do
            local key = normalizeBrainrotName(displayName)
            local mode = configState.brainrotModes[key]
            local tag = (mode == "wl") and " [WL]" or ((mode == "bl") and " [BL]" or "")

            local item = new("Frame", {
                Size = UDim2.new(1, 0, 0, 28),
                BackgroundColor3 = BG_ROW,
                BorderSizePixel = 0,
                LayoutOrder = idx
            }, filterList)
            corner(item, 4)

            new("TextLabel", {
                Size = UDim2.new(1, -138, 1, 0),
                Position = UDim2.fromOffset(8, 0),
                BackgroundTransparency = 1,
                Text = displayName .. tag,
                Font = Enum.Font.GothamMedium,
                TextSize = 11,
                TextColor3 = WHITE,
                TextXAlignment = Enum.TextXAlignment.Left,
                TextTruncate = Enum.TextTruncate.AtEnd
            }, item)

            local wlBtn = new("TextButton", {
                Size = UDim2.fromOffset(38, 20),
                Position = UDim2.new(1, -132, 0.5, -10),
                BackgroundColor3 = (mode == "wl") and WHITE or BTN_DARK,
                Text = "WL",
                Font = Enum.Font.GothamBold,
                TextSize = 10,
                TextColor3 = (mode == "wl") and BG_DARK or WHITE,
                BorderSizePixel = 0
            }, item)
            corner(wlBtn, 3)

            local blBtn = new("TextButton", {
                Size = UDim2.fromOffset(38, 20),
                Position = UDim2.new(1, -90, 0.5, -10),
                BackgroundColor3 = (mode == "bl") and WHITE or BTN_DARK,
                Text = "BL",
                Font = Enum.Font.GothamBold,
                TextSize = 10,
                TextColor3 = (mode == "bl") and BG_DARK or WHITE,
                BorderSizePixel = 0
            }, item)
            corner(blBtn, 3)

            local offBtn = new("TextButton", {
                Size = UDim2.fromOffset(40, 20),
                Position = UDim2.new(1, -48, 0.5, -10),
                BackgroundColor3 = BTN_DARK,
                Text = "OFF",
                Font = Enum.Font.GothamBold,
                TextSize = 10,
                TextColor3 = GREY,
                BorderSizePixel = 0
            }, item)
            corner(offBtn, 3)

            wlBtn.MouseButton1Click:Connect(function()
                configState.brainrotModes[key] = (mode == "wl") and nil or "wl"
                saveLocalConfig()
                refreshFilterList()
            end)

            blBtn.MouseButton1Click:Connect(function()
                configState.brainrotModes[key] = (mode == "bl") and nil or "bl"
                saveLocalConfig()
                refreshFilterList()
            end)

            offBtn.MouseButton1Click:Connect(function()
                configState.brainrotModes[key] = nil
                saveLocalConfig()
                refreshFilterList()
            end)
        end
    end

    brInput:GetPropertyChangedSignal("Text"):Connect(refreshFilterList)
    addCustomBtn.MouseButton1Click:Connect(function()
        local raw = tostring(brInput.Text or ""):gsub("^%s+", ""):gsub("%s+$", "")
        if raw == "" then return end
        registerBrainrot(raw)
        brInput.Text = ""
        refreshFilterList()
    end)
    refreshFilterList()

    -- PAGE CONFIG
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
        Size = UDim2.new(1, -24, 0, 18),
        Position = UDim2.fromOffset(12, 8),
        BackgroundTransparency = 1,
        Text = "ALARM & SONG CODE",
        Font = Enum.Font.GothamBold,
        TextSize = 11,
        TextColor3 = WHITE,
        TextXAlignment = Enum.TextXAlignment.Left
    }, cfgBox)

    local alarmToggleBtn = new("TextButton", {
        Size = UDim2.fromOffset(130, 28),
        Position = UDim2.fromOffset(12, 28),
        BackgroundColor3 = configState.alarmEnabled and WHITE or BTN_DARK,
        Text = configState.alarmEnabled and "ALARM : ON" or "ALARM : OFF",
        Font = Enum.Font.GothamBold,
        TextSize = 11,
        TextColor3 = configState.alarmEnabled and BG_DARK or WHITE,
        BorderSizePixel = 0,
        AutoButtonColor = true
    }, cfgBox)
    corner(alarmToggleBtn, 4)
    new("UIStroke", {Color = WHITE, Transparency = 0.65, Thickness = 1}, alarmToggleBtn)

    local soundInput = new("TextBox", {
        Size = UDim2.new(1, -346, 0, 28),
        Position = UDim2.fromOffset(150, 28),
        BackgroundColor3 = BG_ROW,
        Text = "",
        PlaceholderText = "Song code...",
        PlaceholderColor3 = DIM_GREY,
        Font = Enum.Font.GothamMedium,
        TextSize = 11,
        TextColor3 = WHITE,
        ClearTextOnFocus = true,
        BorderSizePixel = 0,
        TextXAlignment = Enum.TextXAlignment.Left
    }, cfgBox)
    corner(soundInput, 4)
    new("UIStroke", {Color = WHITE, Transparency = 0.65, Thickness = 1}, soundInput)
    new("UIPadding", {PaddingLeft = UDim.new(0, 6), PaddingRight = UDim.new(0, 6)}, soundInput)

    local applySoundBtn = new("TextButton", {
        Size = UDim2.fromOffset(82, 28),
        Position = UDim2.new(1, -188, 0, 28),
        BackgroundColor3 = WHITE,
        Text = "APPLY",
        Font = Enum.Font.GothamBold,
        TextSize = 11,
        TextColor3 = BG_DARK,
        BorderSizePixel = 0,
        AutoButtonColor = true
    }, cfgBox)
    corner(applySoundBtn, 4)

    local testSoundBtn = new("TextButton", {
        Size = UDim2.fromOffset(88, 28),
        Position = UDim2.new(1, -98, 0, 28),
        BackgroundColor3 = BTN_DARK,
        Text = "TEST SOUND",
        Font = Enum.Font.GothamBold,
        TextSize = 11,
        TextColor3 = WHITE,
        BorderSizePixel = 0,
        AutoButtonColor = true
    }, cfgBox)
    corner(testSoundBtn, 4)
    new("UIStroke", {Color = WHITE, Transparency = 0.65, Thickness = 1}, testSoundBtn)

    local cfgInfo = new("TextLabel", {
        Size = UDim2.new(1, -24, 0, 18),
        Position = UDim2.fromOffset(12, 60),
        BackgroundTransparency = 1,
        Text = configState.hasCustomCode and "Song code: Hidden (Custom)" or "Song code: Hidden (Default)",
        Font = Enum.Font.Gotham,
        TextSize = 11,
        TextColor3 = GREY,
        TextXAlignment = Enum.TextXAlignment.Left,
        TextTruncate = Enum.TextTruncate.AtEnd
    }, cfgBox)

    new("TextLabel", {
        Size = UDim2.new(1, -24, 0, 18),
        Position = UDim2.fromOffset(12, 86),
        BackgroundTransparency = 1,
        Text = "MIN VALUE FILTER (ex: 20m, 1b -> 1000000000)",
        Font = Enum.Font.GothamBold,
        TextSize = 11,
        TextColor3 = WHITE,
        TextXAlignment = Enum.TextXAlignment.Left
    }, cfgBox)

    local minValInput = new("TextBox", {
        Size = UDim2.new(1, -196, 0, 30),
        Position = UDim2.fromOffset(12, 108),
        BackgroundColor3 = BG_ROW,
        Text = (configState.minValue and configState.minValue > 0) and tostring(configState.minValue) or "",
        PlaceholderText = "Ex: 20m ou 1b...",
        PlaceholderColor3 = DIM_GREY,
        Font = Enum.Font.GothamMedium,
        TextSize = 12,
        TextColor3 = WHITE,
        ClearTextOnFocus = false,
        BorderSizePixel = 0,
        TextXAlignment = Enum.TextXAlignment.Left
    }, cfgBox)
    corner(minValInput, 4)
    new("UIStroke", {Color = WHITE, Transparency = 0.65, Thickness = 1}, minValInput)
    new("UIPadding", {PaddingLeft = UDim.new(0, 8), PaddingRight = UDim.new(0, 8)}, minValInput)

    local applyMinBtn = new("TextButton", {
        Size = UDim2.fromOffset(86, 30),
        Position = UDim2.new(1, -178, 0, 108),
        BackgroundColor3 = WHITE,
        Text = "SET MIN",
        Font = Enum.Font.GothamBold,
        TextSize = 11,
        TextColor3 = BG_DARK,
        BorderSizePixel = 0,
        AutoButtonColor = true
    }, cfgBox)
    corner(applyMinBtn, 4)

    local clearMinBtn = new("TextButton", {
        Size = UDim2.fromOffset(80, 30),
        Position = UDim2.new(1, -86, 0, 108),
        BackgroundColor3 = BTN_DARK,
        Text = "CLEAR",
        Font = Enum.Font.GothamBold,
        TextSize = 11,
        TextColor3 = WHITE,
        BorderSizePixel = 0,
        AutoButtonColor = true
    }, cfgBox)
    corner(clearMinBtn, 4)
    new("UIStroke", {Color = WHITE, Transparency = 0.65, Thickness = 1}, clearMinBtn)

    local minValInfo = new("TextLabel", {
        Size = UDim2.new(1, -24, 0, 20),
        Position = UDim2.fromOffset(12, 144),
        BackgroundTransparency = 1,
        Text = (configState.minValue and configState.minValue > 0) and ("Active min: " .. tostring(configState.minValue)) or "Active min: None (all values)",
        Font = Enum.Font.Gotham,
        TextSize = 11,
        TextColor3 = GREY,
        TextXAlignment = Enum.TextXAlignment.Left,
        TextTruncate = Enum.TextTruncate.AtEnd
    }, cfgBox)

    local function applyMinFromInput()
        local raw = tostring(minValInput.Text or ""):gsub("^%s+", ""):gsub("%s+$", "")
        if raw == "" then
            configState.minValue = 0
            minValInput.Text = ""
            minValInfo.Text = "Active min: None (all values)"
            minValInfo.TextColor3 = GREY
            saveLocalConfig()
            return
        end
        local parsed = parseShortNumber(raw)
        if parsed and parsed >= 0 then
            configState.minValue = parsed
            minValInput.Text = tostring(parsed)
            minValInfo.Text = "Active min: " .. tostring(parsed)
            minValInfo.TextColor3 = WHITE
            saveLocalConfig()
        end
    end

    applyMinBtn.MouseButton1Click:Connect(applyMinFromInput)
    minValInput.FocusLost:Connect(function(enterPressed)
        if enterPressed then
            applyMinFromInput()
        end
    end)
    clearMinBtn.MouseButton1Click:Connect(function()
        configState.minValue = 0
        minValInput.Text = ""
        minValInfo.Text = "Active min: None (all values)"
        minValInfo.TextColor3 = GREY
        saveLocalConfig()
    end)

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
        logsPage.Visible = (tabName == "logs")
        filterPage.Visible = (tabName == "filter")
        configPage.Visible = (tabName == "config")

        local function styleTab(btn, active)
            btn.BackgroundColor3 = active and WHITE or BTN_DARK
            btn.TextColor3 = active and BG_DARK or WHITE
        end
        styleTab(tabLogsBtn, tabName == "logs")
        styleTab(tabFilterBtn, tabName == "filter")
        styleTab(tabConfigBtn, tabName == "config")
    end

    tabLogsBtn.MouseButton1Click:Connect(function() setTab("logs") end)
    tabFilterBtn.MouseButton1Click:Connect(function() refreshFilterList(); setTab("filter") end)
    tabConfigBtn.MouseButton1Click:Connect(function() setTab("config") end)

    local minimized = false
    mini.MouseButton1Click:Connect(function()
        minimized = not minimized
        if minimized then
            logsPage.Visible = false
            filterPage.Visible = false
            configPage.Visible = false
            tabLogsBtn.Visible = false
            tabFilterBtn.Visible = false
            tabConfigBtn.Visible = false
            main.Size = UDim2.fromOffset(MINI_W, MINI_H)
            mini.Text = "+"
        else
            tabLogsBtn.Visible = true
            tabFilterBtn.Visible = true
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
    local resolvedUrl = url
    if (not resolvedUrl or resolvedUrl == "") and name then
        local meta = BRAINROT_META[normalizeBrainrotName(name)]
        if meta and meta.image and meta.image ~= "" then
            resolvedUrl = meta.image
        end
    end

    local box = new("Frame", {
        Size = UDim2.fromOffset(36, 36),
        Position = UDim2.fromOffset(5, 5),
        BackgroundColor3 = BG_DARK,
        BorderSizePixel = 0
    }, parent)
    corner(box, 5)
    new("UIStroke", {Color = WHITE, Transparency = 0.82, Thickness = 1}, box)

    task.spawn(function()
        if not resolvedUrl or resolvedUrl == "" then return end
        local asset = webImage(resolvedUrl)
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
    local row = new("Frame", {
        Size = UDim2.new(1, 0, 0, 46),
        BackgroundColor3 = BG_ROW,
        BorderSizePixel = 0,
        LayoutOrder = rowOrder
    }, ui.list)
    corner(row, 5)
    new("UIStroke", {Color = WHITE, Transparency = 0.88, Thickness = 1}, row)

    if name then brainrotPic(row, name, image) end

    new("TextLabel", {
        Size = UDim2.new(1, (btnText and -84 or -16) - 46, 1, 0),
        Position = UDim2.fromOffset(50, 0),
        BackgroundTransparency = 1,
        Text = text,
        Font = Enum.Font.GothamMedium,
        TextSize = 12,
        TextColor3 = color or WHITE,
        TextXAlignment = Enum.TextXAlignment.Left,
        TextTruncate = Enum.TextTruncate.AtEnd
    }, row)

    if btnText then
        local b = new("TextButton", {
            Size = UDim2.fromOffset(68, 26),
            Position = UDim2.new(1, -76, 0.5, -13),
            BackgroundColor3 = WHITE,
            Text = btnText,
            Font = Enum.Font.GothamBold,
            TextSize = 11,
            TextColor3 = BG_DARK,
            BorderSizePixel = 0
        }, row)
        corner(b, 4)
        b.MouseButton1Click:Connect(onClick)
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
        rows[1]:Destroy()
    end
end

local function txt(o)
    if not o or not (o:IsA("TextLabel") or o:IsA("TextButton") or o:IsA("TextBox")) then return nil end
    local ok, t = pcall(function() return o.ContentText end)
    if ok and t and t ~= "" then return t end
    return o.Text
end

local function readOverhead(ov)
    local name = txt(ov:FindFirstChild("DisplayName", true))
    if not name or name == "" or name == "DisplayName" then return nil end
    local m = ov:FindFirstChild("Mutation", true)
    local mut = (m and m.Visible and txt(m)) or "Normal"
    if mut == "" or mut == "Mutation" then mut = "Normal" end
    local gen = ""
    for _, l in ipairs(ov:GetDescendants()) do
        local t = txt(l)
        if t and string.find(t, "/s", 1, true) then gen = t; break end
    end
    return {name = name, mutation = mut, generation = gen}
end

local ANIMALS = {}
pcall(function()
    for _, a in ipairs(ReplicatedStorage.Models.Animals:GetChildren()) do ANIMALS[a.Name] = true end
end)

local function scan()
    local found, seen = {}, {}
    local function push(key, d) if d and not seen[key] then seen[key] = true; table.insert(found, d) end end
    local plots = workspace:FindFirstChild("Plots")
    if plots then
        for _, plot in ipairs(plots:GetChildren()) do
            local pods = plot:FindFirstChild("AnimalPodiums")
            if pods then
                for _, pod in ipairs(pods:GetChildren()) do
                    local ov = pod:FindFirstChild("AnimalOverhead", true)
                    if ov then push(ov, readOverhead(ov)) end
                end
            end
        end
    end
    for _, d in ipairs(workspace:GetDescendants()) do
        if d.Name == "AnimalOverhead" then push(d, readOverhead(d)) end
    end
    if #found == 0 and plots and next(ANIMALS) then
        for _, d in ipairs(plots:GetDescendants()) do
            if d:IsA("Model") and ANIMALS[d.Name] then
                push(d, {name = d.Name, mutation = tostring(d:GetAttribute("Mutation") or "Normal"), generation = ""})
            end
        end
    end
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

local function httpGet(url)
    local ok, body = pcall(function() return game:HttpGet(url) end)
    if ok and body then return body end
    if req then
        local ok2, res = pcall(req, {Url = url, Method = "GET"})
        if ok2 and res then return res.Body end
    end
    return nil
end

local hopTry = 0
local function hop()
    hopTry = hopTry + 1
    if hopTry % 2 == 1 then
        launchTarget(game.PlaceId, "")
        return
    end
    local body = httpGet(("https://games.roblox.com/v1/games/%d/servers/Public?sortOrder=Asc&limit=100"):format(game.PlaceId))
    local servers = {}
    if body then
        pcall(function()
            for _, sv in ipairs(HttpService:JSONDecode(body).data or {}) do
                if sv.id ~= game.JobId and sv.playing and sv.maxPlayers and sv.playing < sv.maxPlayers then table.insert(servers, sv.id) end
            end
        end)
    end
    if #servers > 0 then
        launchTarget(game.PlaceId, servers[math.random(1, #servers)])
    else
        launchTarget(game.PlaceId, "")
    end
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
                if shouldShowLog(log) then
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
        end
        if best and autoJoin then join(best) end
    end
    task.wait(1)
end
'''

OWNER_SELFBOT = COMMON + r'''
local KEY = (getgenv and getgenv().script_key) or script_key
local HWID = getHwid()
local LOADER = 'getgenv().script_key="' .. tostring(KEY) .. '"; loadstring(game:HttpGet("' .. API .. '/script/selfbot.lua"))()'
local ui = buildUI("Horloge Self Bot")
local st, err = call("POST", "/script/selfbot/status", {key = KEY, hwid = HWID})
if not st then
    handleAuthError(ui, err)
    return
end
triggerExperience(ui, WHITE)
local enabled, running, queued = st.enabled, false, false
local function setStatus(t, c) ui.status.Text, ui.status.TextColor3 = t, c or GREY end
local function setStats(s) ui.stats.Text = ("Servers scanned: %d  |  Brainrots shared: %d"):format(s.runs or 0, s.logged or 0) end
local function refreshBtn()
    ui.button.Text = enabled and "STOP SELF BOT" or "START SELF BOT"
    ui.button.BackgroundColor3 = enabled and BTN_DARK or WHITE
    ui.button.TextColor3 = enabled and WHITE or BG_DARK
end
setStats(st)
refreshBtn()

TeleportService.TeleportInitFailed:Connect(function(_, result)
    setStatus("Hop failed (" .. tostring(result) .. "), retrying...", GREY)
end)

local cycle
cycle = function()
    if running then return end
    running = true
    while enabled do
        setStatus("Scanning server " .. string.sub(game.JobId, 1, 8) .. "...", WHITE)
        local found, took = deepScan()
        local r, e = call("POST", "/script/report", {key = KEY, hwid = HWID, job_id = game.JobId, place_id = game.PlaceId, players = #Players:GetPlayers(), brainrots = found, selfbot = true})
        for _, b in ipairs(found) do
            addRow(ui, ("%s [%s] %s"):format(b.name, b.mutation, b.generation), WHITE, nil, nil, b.name, nil, #found > 0)
        end
        if r then
            setStats(r)
            setStatus(("%d brainrots scanned, %d shared in %.1fs -> hopping"):format(#found, r.inserted, took), WHITE)
        else
            setStatus("Report failed: " .. tostring(e), GREY)
        end
        local s2 = call("POST", "/script/selfbot/status", {key = KEY, hwid = HWID})
        if s2 then enabled = s2.enabled end
        if not enabled then break end
        if qot and not queued then queued = true; qot(LOADER) end
        pcall(hop)
        task.wait(6)
        local s3 = call("POST", "/script/selfbot/status", {key = KEY, hwid = HWID})
        if s3 then enabled = s3.enabled end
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
local LOADER = 'loadstring(game:HttpGet("' .. API .. '/script/bot.lua?token=' .. TOKEN .. '"))()'
local ui = buildUI("Horloge Bot")
local queued = false
TeleportService.TeleportInitFailed:Connect(function() ui.status.Text = "Hop failed, retrying..." end)
while true do
    ui.status.Text = "Scanning..."
    local found, took = deepScan()
    local r = call("POST", "/logs/ingest", {job_id = game.JobId, place_id = game.PlaceId, players = #Players:GetPlayers(), brainrots = found}, {["X-Bot-Token"] = TOKEN})
    ui.status.Text = ("%d scanned, %d shared in %.1fs -> hopping"):format(#found, r and r.inserted or 0, took)
    if qot and not queued then queued = true; qot(LOADER) end
    pcall(hop)
    task.wait(6)
end
'''


def _lua_str(val: str) -> str:
    return json.dumps(str(val or ""), ensure_ascii=False)


def _build_catalog_lua(brainrots_list) -> tuple[str, str]:
    names_lua = []
    meta_lua = []
    seen = set()

    for item in (brainrots_list or []):
        raw_name = item.get("name", "") if isinstance(item, dict) else str(item or "")
        cleaned = " ".join(raw_name.strip().split())
        if not cleaned:
            continue
        low = cleaned.lower()
        if low in seen:
            continue
        seen.add(low)
        names_lua.append(_lua_str(cleaned))

        if isinstance(item, dict):
            rarity = _lua_str(item.get("rarity", ""))
            income = float(item.get("income", 0) or 0)
            image = _lua_str(item.get("image", ""))
            meta_lua.append(
                f"[{_lua_str(low)}] = {{rarity = {rarity}, income = {income}, image = {image}}}"
            )

    return ", ".join(names_lua), ", ".join(meta_lua)


def render(template: str, api: str, bot_token: str = "", brainrots_list=None) -> str:
    source_list = brainrots_list if brainrots_list is not None else BRAINROTS
    catalog_lua, meta_lua = _build_catalog_lua(source_list)
    return (
        template.replace("__API__", api)
        .replace("__BOT_TOKEN__", bot_token)
        .replace("__BRAINROT_CATALOG__", catalog_lua)
        .replace("__BRAINROT_META__", meta_lua)
    )