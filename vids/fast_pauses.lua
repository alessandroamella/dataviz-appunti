-- mpv script: speech at 1.5x, pauses at 6x. Started by vids/watch.
-- Pauses come from vids/pauses/NAME.txt (see find_pauses.py), subtitles from vids/subs/NAME.srt.
-- [ and ] change the speech speed as usual; n turns the fast pauses off and on.
local utils = require 'mp.utils'
local opts = { speech = 1.5, pause = 6, lead = 0.3 }  -- lead: real seconds to slow down before speech
require 'mp.options'.read_options(opts, 'fast_pauses')

local root = mp.get_script_directory() or utils.split_path(debug.getinfo(1, 'S').source:sub(2))
local pauses, loaded, enabled, fast, speech = {}, false, true, false, opts.speech

local function set_fast(on)
    if on == fast then return end
    fast = on
    mp.set_property_number('volume-gain', on and -12 or 0)
    mp.set_property_number('speed', on and opts.pause or speech)
end

local function in_pause(t)
    local lo, hi = 1, #pauses
    while lo <= hi do
        local mid = math.floor((lo + hi) / 2)
        local p = pauses[mid]
        if t < p[1] then hi = mid - 1
        elseif t >= p[2] then lo = mid + 1
        else return t < p[2] - opts.lead * opts.pause end
    end
    return false
end

mp.observe_property('time-pos', 'number', function(_, t)
    if t then set_fast(enabled and in_pause(t)) end
end)

-- remember the speed the user picks with [ ] { } or backspace
mp.observe_property('speed', 'number', function(_, s)
    if loaded and s and not fast and s ~= opts.pause then speech = s end
end)

mp.register_event('file-loaded', function()
    local name = mp.get_property('filename/no-ext')
    pauses = {}
    local f = io.open(utils.join_path(root, 'pauses/' .. name .. '.txt'))
    if f then
        for a, b in f:read('*a'):gmatch('(%S+) (%S+)') do pauses[#pauses + 1] = { tonumber(a), tonumber(b) } end
        f:close()
    else
        mp.osd_message('No pause list for ' .. name .. ': run vids/find_pauses.py', 5)
    end
    local srt = utils.join_path(root, 'subs/' .. name .. '.srt')
    if utils.file_info(srt) then mp.commandv('sub-add', srt, 'select') end
    fast = false
    mp.set_property_number('volume-gain', 0)
    mp.set_property_number('speed', speech)
    loaded = true
end)

mp.add_key_binding('n', 'toggle-fast-pauses', function()
    enabled = not enabled
    if not enabled then set_fast(false) end
    mp.osd_message('Fast pauses ' .. (enabled and 'on' or 'off'))
end)
