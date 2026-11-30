-- Keep Markdown readable on GitHub; use editable vector TikZ in the PDF.
function Para(el)
  if #el.content == 1 and el.content[1].t == 'Image' then
    local img = el.content[1]
    local name = img.src:match('figures/(.-)%.png$')
    if name then
      local caption = pandoc.utils.stringify(img.caption):gsub('%%','\\%%'):gsub('&','\\&'):gsub('_','\\_')
      return pandoc.RawBlock('latex', '\\begin{figure}[htbp]\n\\centering\n\\input{figures/'..name..'.tex}\n\\caption{'..caption..'}\\label{fig:'..name..'}\n\\end{figure}')
    end
    if img.src:match('Tobacco_Advertising/data/ads/') then
      local path = img.src:gsub('^%.%./%.%./', '../')
      local caption = pandoc.utils.stringify(img.caption):gsub('%%','\\%%'):gsub('&','\\&'):gsub('_','\\_')
      return pandoc.RawBlock('latex', '\\begin{figure}[H]\n\\centering\n\\includegraphics[width=.85\\linewidth,height=.50\\textheight,keepaspectratio]{'..path..'}\n\\caption{'..caption..'}\n\\end{figure}')
    end
  end
end
function Header(el)
  local prefix = PANDOC_STATE.input_files[1]:match("(M%d+)_") or (PANDOC_STATE.input_files[1]:match('Tobacco_Advertising') and 'C01') or (PANDOC_STATE.input_files[1]:match('Grubhub') and 'C02') or (PANDOC_STATE.input_files[1]:match('Utility_Calls_and_Household_Costs') and 'C03') or "module"
  el.identifier = prefix .. "-" .. el.identifier
  -- LaTeX supplies chapter and section numbers; retain explicit IDs in Markdown.
  if el.content[1] and el.content[1].t == 'Str' then
    local s = el.content[1].text
    if s:match('^M%d+%.$') or s:match('^%d+%.[%d%.]+$') then
      table.remove(el.content, 1)
      if el.content[1] and el.content[1].t == 'Space' then table.remove(el.content, 1) end
    end
  end
  if prefix == 'M09' and el.level == 2 then
    return {pandoc.RawBlock('latex','\\Needspace{8\\baselineskip}'), el,
            pandoc.RawBlock('latex','\\noindent')}
  end
  if (prefix == 'C02' and el.level == 3) or (prefix == 'C03' and (el.level == 2 or el.level == 3)) then
    return {pandoc.RawBlock('latex','\\Needspace{12\\baselineskip}'), el,
            pandoc.RawBlock('latex','\\noindent')}
  end
  return {el, pandoc.RawBlock('latex','\\noindent')}
end
function Link(el)
  -- Module sources are one directory deeper than the assembled PDF.
  if el.target:match('^%.%./%.%./') then
    el.target = el.target:gsub('^%.%./%.%./','../')
  elseif el.target:match('^%.%./cases/') then
    el.target = el.target:gsub('^%.%./cases/', 'cases/')
  end
  return el
end

function BlockQuote(el)
  -- Preserve ordinary Markdown quotations; box explicitly identified call excerpts.
  if el.content[1] and pandoc.utils.stringify(el.content[1]):match('^Call Excerpt:') then
    local out = {pandoc.RawBlock('latex', '\\par\\medskip\\Needspace{11\\baselineskip}\n\\noindent\\fcolorbox{IlliniOrange}{IlliniOrange!4}{\\begin{minipage}{\\dimexpr\\linewidth-2\\fboxsep-2\\fboxrule\\relax}\n\\setlength{\\parindent}{0pt}')}
    for _, block in ipairs(el.content) do table.insert(out, block) end
    table.insert(out, pandoc.RawBlock('latex', '\\end{minipage}}\\par\\medskip'))
    return out
  end
end

function Table(el)
  -- Pandoc 2.12 rounds LaTeX column proportions to two decimals. Ensure
  -- those rounded proportions sum to one, preventing table overflow.
  local total = 0
  for _, spec in ipairs(el.colspecs) do total = total + (spec[2] or 0) end
  if total > 0 then
    local assigned = 0
    for i, spec in ipairs(el.colspecs) do
      local percent
      if i == #el.colspecs then percent = 100 - assigned
      else percent = math.floor(100 * (spec[2] or 0) / total) end
      spec[2] = percent / 100
      assigned = assigned + percent
    end
  end
  return el
end
