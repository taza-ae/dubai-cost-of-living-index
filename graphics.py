"""Taza · editable vector charts generated from the published tables."""
from html import escape
import math

INK, TEAL, ORANGE, GRAY, GRID = "#10284c", "#007568", "#cb5020", "#435c74", "#d6e1e8"
MTH = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()


def date(m):
    return MTH[int(m[5:])-1]+" "+m[:4]


class Chart:
    def __init__(self, heading, sub, desc):
        self.svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 620" width="1080" height="620" role="img">',
                    '<title>'+escape(heading)+'</title><desc>'+escape(desc)+'</desc>',
                    '<rect width="1080" height="620" fill="#fff"/>',
                    '<g font-family="Arial, Helvetica, sans-serif">']
        self.rect(44,32,10,58,TEAL)
        self.txt(73,54,heading,32,INK,700)
        self.txt(73,88,sub,20,GRAY)

    def txt(self,x,y,t,size=18,color=INK,weight=400,anchor="start"):
        self.svg.append(f'<text x="{x:.2f}" y="{y:.2f}" fill="{color}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{escape(str(t))}</text>')

    def rect(self,x,y,w,h,col):
        self.svg.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="3" fill="{col}"/>')

    def line(self,x,y,x2,y2,col=GRID,w=1.5):
        self.svg.append(f'<path d="M{x:.2f} {y:.2f}L{x2:.2f} {y2:.2f}" stroke="{col}" stroke-width="{w}"/>')

    def end(self,note,credit="DDSE · Consumer Price Index and Residential Rent Price Index"):
        self.txt(44,548,note,18,GRAY)
        self.line(44,566,1036,566)
        self.txt(44,599,credit,17,GRAY)
        self.txt(1036,599,"Taza · taza.ae",19,INK,700,"end")
        return "\n".join(self.svg+["</g></svg>",""])


def timeline(rows,series,heading,sub,note,credit,percent=False):
    c = Chart(heading,sub,sub+". "+note)
    values = [r[k] for r in rows for k,_,_ in series]
    lo,hi = min(values),max(values)
    if percent:
        lo,hi = min(0,lo),max(0,hi)
    step = next(s for s in [.25,.5,1,2,2.5,5,10,20,25,50,100,200,500] if (hi-lo)/s <= 6)
    lo,hi = math.floor(lo/step)*step, math.ceil(hi/step)*step
    if lo == hi:
        hi += step
    x = lambda i: 105+885*i/(len(rows)-1)
    y = lambda v: 463-275*(v-lo)/(hi-lo)
    for j in range(round((hi-lo)/step)+1):
        val = lo+j*step
        c.line(x(0),y(val),x(len(rows)-1),y(val),GRAY if val==0 else GRID)
        c.txt(88,y(val)+6,f"{val:g}"+("%" if percent else ""),17,GRAY,400,"end")
    for i in [round(n*(len(rows)-1)/5) for n in range(6)]:
        c.txt(x(i),501,date(rows[i]["month"]),17,GRAY,400,"middle")
    for n,(k,label,col) in enumerate(series):
        value = rows[-1][k]
        left = 61+n*498
        c.rect(left,132,28,6,col)
        c.txt(left+40,142,f"{label}   {value:.2f}"+("%" if percent else ""),21,col,700)
        pts = " ".join(f"{x(i):.2f},{y(r[k]):.2f}" for i,r in enumerate(rows))
        c.svg.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>')
        c.svg.append(f'<circle cx="{x(len(rows)-1):.2f}" cy="{y(value):.2f}" r="6" fill="{col}" stroke="white" stroke-width="2"/>')
    return c.end(note,credit)


def drivers(row):
    rate = row["yoy_pct"]
    note = "Contributions sum to the annual change before rounding. Rent replaces the CPI housing division."
    sub = f'{date(row["month"])}  ·  Contribution to the {rate:+.2f}% annual change in the new flat basket, percentage points'
    series = [("Transport", row["transport_pp"], TEAL),("Food and beverages", row["food_pp"], TEAL),
              ("New flat rents", row["rent_pp"], ORANGE),("Other ten divisions", row["other_pp"], INK)]
    c = Chart("Which prices moved the budget?",sub,". ".join(f"{label} {v:+.2f}" for label,v,_ in series))
    low,high = min([0]+[v for _,v,_ in series]),max([0]+[v for _,v,_ in series])
    x = lambda v: 345 + (v-low)*575/(high-low or 1)
    c.line(x(0),139,x(0),483,GRAY,2)
    for j,(label,v,col) in enumerate(series):
        y = 180+86*j
        c.txt(44,y+7,label,21,INK,700)
        c.rect(min(x(0),x(v)),y-20,abs(x(v)-x(0)),40,col)
        c.txt(x(v)+(13 if v>=0 else -13),y+8,f"{v:+.2f}",22,col,700,"start" if v>=0 else "end")
    return c.end(note)


def charts(main,history):
    end = date(main[-1]["month"])
    ddse = "DDSE · Consumer Price Index and Residential Rent Price Index"
    window = main[-36:]
    change = [r for r in history if r["nonhousing_yoy_pct"] is not None][-60:]
    annual = [dict(r, combined=r["food_pp"]+r["transport_pp"]) for r in main if r["rent_pp"] is not None][-36:]
    return {
        "chart.svg":timeline(annual,[("combined","Transport and food",TEAL),("rent_pp","New flat rents",ORANGE)],
            "What drove the change in a Dubai renter’s budget?",
            f'{date(annual[0]["month"])} – {end}  ·  Contributions to annual growth in percentage points  ·  Last values shown',
            "The two lines show three of the 13 components. Other divisions also contribute to the total.",ddse),
        "leases.svg":timeline(window,[("flat_new","New flat basket",TEAL),("flat_renew","Flat renewal basket",ORANGE)],
            "Two leases, the same shopping basket",
            f'{date(window[0]["month"])} – {end}  ·  January 2025 = 100  ·  Labels show the last month',
            "Only the rent series changes. Each line measures price growth from its own starting level.",ddse),
        "drivers.svg":drivers(main[-1]),
        "history.svg":timeline(change,[("nonhousing_yoy_pct","Outside housing",TEAL),("housing_yoy_pct","CPI housing and utilities",ORANGE)],
            "Prices inside and outside the home",
            f'{date(change[0]["month"])} – {end}  ·  Year-on-year change  ·  Labels show the last month',
            "Outside housing uses fixed January 2025 weights. The housing line uses the full CPI division.",
            "DDSE · Consumer Price Index, base 2024. Taza calculations.",True)
    }
