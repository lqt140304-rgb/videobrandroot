-- Dán 1 dòng vào Command Bar là chạy cả bộ script, khỏi copy từng file.
-- Trên máy:   python -m http.server 8765 --bind 127.0.0.1 --directory <thư mục dự án>
-- Trong Studio: loadstring(game:GetService("HttpService"):GetAsync("http://127.0.0.1:8765/nap.lua"))()
-- (bật Game Settings > Security > Allow HTTP Requests; chỉ chạy script của chính bạn)
local Http = game:GetService("HttpService")
local base = "http://127.0.0.1:8765/"
local files = { "boi_canh.lua", "dao_cu.lua", "cai_dat_canh.lua" } -- sửa theo dự án

local chunks = {}
for _, path in files do -- kiểm cú pháp hết rồi mới chạy
	local chunk, err = loadstring(Http:GetAsync(base .. path), "@" .. path)
	assert(chunk, "COMPILE FAIL " .. path .. ": " .. tostring(err))
	chunks[#chunks + 1] = { path = path, run = chunk }
end
for _, c in chunks do
	local ok, result = pcall(c.run)
	assert(ok, "FAIL " .. c.path .. ": " .. tostring(result))
	print("OK " .. c.path)
end
