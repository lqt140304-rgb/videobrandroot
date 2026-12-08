-- ModuleScript trong ReplicatedStorage: đặt tư thế + đổi mặt cho avatar AI (rig AnimationConstraint).
-- Tay chân: hướng đích trong hệ của nhân vật {phải, lên, trước}. Thân/đầu: độ {cúi, quay trái, nghiêng phải}.
-- Đầu rời nằm trong Model "DauVe" có MeshPart "Mat" chứa Decal "BieuCam".
local M={}
local CHILD={RightUpperArm="RightElbow",RightLowerArm="RightWrist",LeftUpperArm="LeftElbow",LeftLowerArm="LeftWrist",
 RightUpperLeg="RightKnee",RightLowerLeg="RightAnkle",LeftUpperLeg="LeftKnee",LeftLowerLeg="LeftAnkle"}
function M.pose(model, rots)
  rots=rots or {}
  local root=model.HumanoidRootPart
  local cons,by,rel={},{},{}
  for _,c in ipairs(model:GetDescendants()) do
    if c:IsA("AnimationConstraint") and c.Attachment0 and c.Attachment1 then
      local p0=c.Attachment0:FindFirstAncestorWhichIsA("BasePart")
      rel[c]=p0.CFrame:ToObjectSpace(c.Attachment0.WorldCFrame)
      cons[p0]=cons[p0] or {} table.insert(cons[p0],c) by[c.Name]=c
    elseif c:IsA("BasePart") then c.Anchored=true end
  end
  local frame=CFrame.lookAt(root.Position, root.Position+root.CFrame.LookVector*Vector3.new(1,0,1))
  local function walk(part)
    for _,c in ipairs(cons[part] or {}) do
      local p1=c.Attachment1.Parent
      local joint=part.CFrame*rel[c]
      local cf=joint*c.Attachment1.CFrame:Inverse()
      local r=rots[p1.Name]
      local childName=CHILD[p1.Name]
      if r and childName then
        local nxt=by[childName]
        local from=cf:VectorToWorldSpace(rel[nxt].Position-c.Attachment1.Position).Unit
        local to=frame:VectorToWorldSpace(Vector3.new(r[1],r[2],-r[3])).Unit
        local axis=from:Cross(to)
        local R=CFrame.identity
        if axis.Magnitude>1e-4 then R=CFrame.fromAxisAngle(axis.Unit, math.acos(math.clamp(from:Dot(to),-1,1))) end
        cf=CFrame.new(joint.Position)*R*CFrame.new(-joint.Position)*cf
      elseif r then
        local R=frame.Rotation*CFrame.Angles(math.rad(-r[1]),math.rad(r[2]),math.rad(-r[3]))*frame.Rotation:Inverse()
        cf=CFrame.new(joint.Position)*R*CFrame.new(-joint.Position)*cf
      end
      p1.CFrame=cf
      walk(p1)
    end
  end
  walk(root)
end

local DOWN_R={0.18,-1,0} local DOWN_L={-0.18,-1,0}
M.POSES={
  dung={RightUpperArm=DOWN_R,RightLowerArm={0.08,-1,0.08},LeftUpperArm=DOWN_L,LeftLowerArm={-0.08,-1,0.08}},
  chi_tay={RightUpperArm={0.25,-0.15,1},RightLowerArm={0.05,0.05,1},LeftUpperArm=DOWN_L,LeftLowerArm={-0.08,-1,0.1}},
  chap_tay_lo={RightUpperArm={0.25,-1,0.25},RightLowerArm={-0.8,0.1,0.7},LeftUpperArm={-0.25,-1,0.25},LeftLowerArm={0.8,0.1,0.7},Head={12,0,6}},
  gai_dau={RightUpperArm={0.8,0.25,0.35},RightLowerArm={-0.55,0.85,-0.1},LeftUpperArm=DOWN_L,LeftLowerArm={-0.05,-1,0.1},Head={8,0,-8},UpperTorso={6,0,0}},
}

-- Điền asset id decal bạn tự tải lên (tên model nhân vật -> biểu cảm -> id).
local MAT={
  ["NhanVat"]={binh_thuong=0,buon=0,cuoi=0,gian=0,nghi_ngo=0,soc=0,so=0,nham_mat=0},
}
function M.face(model,name)
  local id=assert(MAT[model.Name] and MAT[model.Name][name],"no face "..model.Name.." "..tostring(name))
  local base=model.DauVe.Mat.BieuCam
  base.Texture="rbxassetid://"..id
  base.Transparency=1
  -- một decal cho mỗi mặt, bật/tắt bằng Transparency: đổi Texture sẽ chớp trắng lúc tải
  for key,faceId in pairs(MAT[model.Name]) do
    local d=model.DauVe.Mat:FindFirstChild("F_"..key)
    if not d then d=base:Clone() d.Name="F_"..key d.Texture="rbxassetid://"..faceId d.Parent=model.DauVe.Mat end
    d.Transparency=key==name and 0 or 0.999
  end
end
-- đầu rời không nối khớp: gắn lại sau khi tạo tư thế
function M.head(model)
  local head,d=model.Head,model.DauVe
  d.PrimaryPart=d.Mat
  d:PivotTo(head.CFrame*CFrame.new(0,0.12,0))
end
return M
