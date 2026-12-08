// Student Hub — local launcher widget for Scriptable.
// Original implementation. No network requests, scraping, credentials or student records.
// Reference: https://docs.scriptable.app/listwidget/ and https://docs.scriptable.app/widgettext/
const base = "https://ryanlcole.github.io/Student-hub/";
const items = [["Today","Home"],["Tasks","Tasks"],["Calendar","Calendar"],["Library","Library"],["Study","Companion"],["Community","Community"],["Life skills","Life"],["Inbox","Inbox"]];
const w = new ListWidget();
w.backgroundColor = Color.dynamic(new Color("#e9f0f8"),new Color("#14202c"));
w.setPadding(12,12,12,12);
w.url = base;
const header = w.addText("Student Hub");
header.font = Font.boldSystemFont(15);
header.textColor = Color.dynamic(new Color("#173b58"),new Color("#dcecff"));
w.addSpacer(7);
const parameter = String(args.widgetParameter || "").trim().toLowerCase();
const chosen = items.find(x => x[0].toLowerCase() === parameter || x[1].toLowerCase() === parameter);
if (chosen || config.widgetFamily === "small") {
  const item = chosen || items[1];
  const t = w.addText(item[0]);
  t.font = Font.boldSystemFont(20);
  t.textColor = Color.dynamic(new Color("#215ca8"),new Color("#a7caff"));
  w.addSpacer(4);
  const sub = w.addText("Tap to open");
  sub.font = Font.systemFont(11);
  w.url = base + "#" + item[1];
} else {
  for (let i=0; i<items.length; i+=2) {
    const row=w.addStack();
    row.layoutHorizontally();
    for (const item of items.slice(i,i+2)) {
      const tile=row.addStack();
      tile.layoutVertically();
      tile.setPadding(4,5,4,5);
      tile.cornerRadius=8;
      tile.backgroundColor=Color.dynamic(new Color("#ffffff",0.72),new Color("#40556b",0.55));
      tile.url=base+"#"+item[1];
      const label=tile.addText(item[0]);
      label.font=Font.semiboldSystemFont(11);
      label.textColor=Color.dynamic(new Color("#173b58"),new Color("#dcecff"));
      if (item===items[i]) row.addSpacer(6);
    }
    w.addSpacer(3);
  }
}
if (config.runsInWidget) Script.setWidget(w);
else await w.presentMedium();
Script.complete();
