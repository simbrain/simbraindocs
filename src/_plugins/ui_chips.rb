# Styles inline code after rendering. Code marked {: .ui} or {: .sim} in
# Markdown, or starting with "Simulations >", becomes a chip whose " > "
# separators render as styled arrows.

module UiChips
  CODE = %r{<code class="([^"]*)">(.*?)</code>}m
  SEP = '<span class="sep">&#8250;</span>'

  def self.process(html)
    html.gsub(CODE) do
      classes, text = Regexp.last_match(1), Regexp.last_match(2)
      list = classes.split
      if list.include?("ui") || list.include?("sim")
        %(<code class="#{classes}">#{text.gsub(' &gt; ', SEP)}</code>)
      elsif text.start_with?("Simulations &gt;")
        %(<code class="#{classes} sim">#{text.gsub(' &gt; ', SEP)}</code>)
      else
        Regexp.last_match(0)
      end
    end
  end
end

Jekyll::Hooks.register [:pages, :documents], :post_render do |doc|
  doc.output = UiChips.process(doc.output) if doc.output_ext == ".html"
end
