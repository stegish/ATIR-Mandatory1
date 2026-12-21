-- In report_draft.md a figure is written as an image followed, on the next line, by an
-- italic caption "*Figure N. ...*". Turn that pair into a real LaTeX figure. The "Figure N."
-- prefix is dropped because LaTeX numbers figures itself, in the same order.
-- If the image file does not exist yet (e.g. before the analysis has been run), a framed
-- box with the missing path is shown instead, so the rest of the PDF can still be built.
local function exists(path)
  local f = io.open(path, "r")
  if f then f:close() return true end
  return false
end

function Para(el)
  local c = el.content
  if #c == 3 and c[1].t == "Image" and (c[2].t == "SoftBreak" or c[2].t == "LineBreak")
      and c[3].t == "Emph" then
    local cap = c[3].content
    if #cap >= 4 and cap[1].t == "Str" and cap[1].text == "Figure"
        and cap[3].t == "Str" and cap[3].text:match("^%d+%.$") then
      cap = pandoc.List({table.unpack(cap, 5)})
    end
    local img = c[1]
    if not exists(img.src) then
      io.stderr:write("WARNING: figure file not found: " .. img.src .. "\n")
      local inl = pandoc.List({pandoc.RawInline("latex", "\\caption{")})
      inl:extend(cap)
      inl:insert(pandoc.RawInline("latex", "}"))
      return {
        pandoc.RawBlock("latex", "\\begin{figure}\\centering\\fbox{\\parbox[c][4cm][c]"
          .. "{0.9\\linewidth}{\\centering Missing figure: \\path{" .. img.src .. "}}}"),
        pandoc.Plain(inl),
        pandoc.RawBlock("latex", "\\end{figure}"),
      }
    end
    img.attributes.width = img.attributes.width or "80%"  -- {width=...} in the draft wins
    if pandoc.Figure then
      -- pandoc 3: a caption is a property of a Figure block, not of the image.
      img.caption = {}
      return pandoc.Figure({pandoc.Plain({img})}, {pandoc.Plain(cap)})
    end
    img.caption = cap
    img.title = "fig:"
    return pandoc.Para({img})
  end
end

-- Let long file paths in `code` break across lines instead of running into the margin.
function Code(el)
  if FORMAT:match("latex") and el.text:match("[/_]") then
    return pandoc.RawInline("latex", "\\path{" .. el.text .. "}")
  end
end

-- Set the reference list in a smaller font.
function Header(el)
  if FORMAT:match("latex") and pandoc.utils.stringify(el) == "References" then
    return {el, pandoc.RawBlock("latex", "\\footnotesize")}
  end
end

-- A table is written as an italic caption "*Table N. ...*" followed by a pipe table.
-- Pandoc would emit a longtable, which can split across pages away from its caption, so
-- turn the pair into a floating LaTeX table with the caption on top.
local function row_inlines(cells, out)
  for j, cell in ipairs(cells) do
    if j > 1 then out:insert(pandoc.RawInline("latex", " & ")) end
    for _, blk in ipairs(cell) do
      if blk.content then out:extend(blk.content) end
    end
  end
  out:insert(pandoc.RawInline("latex", " \\\\\n"))
end

local function latex_table(tbl, cap)
  local st = pandoc.utils.to_simple_table(tbl)
  local spec = "l" .. string.rep("c", #st.aligns - 1)
  local inl = pandoc.List({pandoc.RawInline("latex", "\\caption{")})
  inl:extend(cap)
  inl:insert(pandoc.RawInline("latex", "}\n\\begin{tabular}{" .. spec .. "}\n\\toprule\n"))
  row_inlines(st.headers, inl)
  inl:insert(pandoc.RawInline("latex", "\\midrule\n"))
  for _, row in ipairs(st.rows) do row_inlines(row, inl) end
  inl:insert(pandoc.RawInline("latex", "\\bottomrule\n\\end{tabular}"))
  return {
    pandoc.RawBlock("latex", "\\begin{table}[htbp]\\centering\\small"),
    pandoc.Plain(inl),
    pandoc.RawBlock("latex", "\\end{table}"),
  }
end

function Pandoc(doc)
  if not FORMAT:match("latex") then return nil end
  local b, out, i = doc.blocks, pandoc.List(), 1
  while i <= #b do
    local cap, tbl = b[i], b[i + 1]
    if cap.t == "Para" and #cap.content == 1 and cap.content[1].t == "Emph"
        and tbl and tbl.t == "Table" then
      local inl = cap.content[1].content
      if #inl >= 4 and inl[1].t == "Str" and inl[1].text == "Table"
          and inl[3].t == "Str" and inl[3].text:match("^%d+%.$") then
        inl = pandoc.List({table.unpack(inl, 5)})
      end
      out:extend(latex_table(tbl, inl))
      i = i + 2
    else
      out:insert(b[i])
      i = i + 1
    end
  end
  doc.blocks = out
  return doc
end
