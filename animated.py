from pyecharts.charts import Liquid
from pyecharts import options as opts
from Ipython.display import HTML ,display
chart = (
  Liquid ()
  .add("Progress",[0.78],
       color=["#00E5FF","#7B2FF7"],
       is_outline_show=False)
  .set_global_opts(
    title_opts=opts.TitleOpts(
      title="Python Learning Progress")
  )
)
display(HTML(chart.render_embed()))