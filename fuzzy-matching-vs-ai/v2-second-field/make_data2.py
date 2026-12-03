"""40 new invented records, account question only. Written before the second-field code. id|name|title|company|state|email||account|why"""
import csv
D = dict(A01="tarnwick",A02="bluemarlow",A03="cedarvane",A04="pellbrook",A05="summitquill",A06="sqbuild",A07="orlenpack",A08="orlenpaper",A09="fennelvet",A10="ironmoor",A11="silverthrush",A12="harrowgatebay",A13="lonejuniper",A14="redfallow",A15="mapleden",A16="prairielantern",A17="coralbend",A18="keldstone",A19="firstember",A20="granitewren",A21="baywick",A22="twinalders",A23="hollisverane",A24="everglen",A25="metrovale")
R = """
U01|Tina Royce|Buyer|Tarnwick Trading Group|OH|tina@tarnwick.example||A01|variant
U02|Cal Meyer|Analyst|Tarnwood Trading Inc|OH|cal@tarnwood.example||NEW|look-alike
U03|Bo Lang|Driver|Blue Marlow Logistic|WA|bo@bluemarlow.example||A02|typo
U04|Joy Pell|Owner|Blue Marlin Logistics|WA|joy@bluemarlin.example||NEW|look-alike
U05|Ada Finn|Hygienist|Cedar Vane Dental Grp|IA|ada.finn@webmail.example||A03|variant, free email
U06|Roy Hart|Dentist|Cedar Vale Dental Group|IA|roy@cedarvale.example||NEW|look-alike
U07|Meg Dorn|Estimator|Pellbrook Roofing|CO|meg@pellbrook.example||A04|variant
U08|Al Cruz|Owner|Pellbrook Plumbing|CO|al@pellbrookplumbing.example||NEW|look-alike
U09|Fern Oaks|Brewer|Summit Quill Brewing|CO|fern@summitquill.example||A05|variant
U10|Wes Tarr|Carpenter|Summit Quill Building Co|CO|wes@sqbuild.example||A06|variant
U11|Lou Hays|Clerk|Summit Quill Group|CO|lou@webmail.example||UNSURE|fits two accounts
U12|Sal Vint|Teacher|Summit Quill Academy|CO|sal@sqacademy.example||NEW|look-alike
U13|Dot Ames|Planner|Orlen Lakes Package Corp|MI|dot@orlenpack.example||A07|typo
U14|Nils Berg|Buyer|Orlen Lakes|MI|nils@webmail.example||UNSURE|fits two accounts
U15|Uma Rao|Sales|Orlen Lakes Paper|MI|uma@orlenpaper.example||A08|variant
U16|Pat Gill|Captain|Orlen Lakes Marina|MI|pat@orlenmarina.example||NEW|look-alike
U17|Eve Stroud|Vet|Fennel Street Vets|VT|eve@fennelvet.example||A09|variant
U18|Ian Moss|Baker|Fennel Street Bakery|VT|ian@fennelbakery.example||NEW|look-alike
U19|Ned Frye|Machinist|Iron Moor Machining|PA|ned@ironmoor-group.example||A10|variant, changed domain
U20|Flo Banks|Teller|Silver Thrush Federal Credit Union|TN|flo@silverthrush.example||A11|variant
U21|Guy Lott|Agent|Silver Thrush Realty|TN|guy@thrushrealty.example||NEW|look-alike
U22|Kay Ross|Rep|Harrowgate Bay Medical|MA|kay@harrowgatebay.example||A12|variant
U23|Dex Shaw|Rep|Harrowgate Medical Supply|MA|dex@harrowgatemed.example||NEW|look-alike
U24|Lyn Cobb|Mechanic|Lone Juniper Fleet Service|TX|lyn@lonejuniper.example||A13|typo
U25|Art Pena|Chef|Lone Juniper Grill|TX|art@junipergrill.example||NEW|look-alike
U26|Bea Nash|Electrician|Red Fallow Electrical|AZ|bea@redfallow.example||A14|variant
U27|Tod Webb|Teacher|Mapleden School Dist. 4|OR|tod@mapleden.example||A15|variant
U28|Gia Roth|Teacher|Mapleden School District 7|OR|gia@mapleden7.example||NEW|look-alike
U29|Hue Tran|Lineman|Prairie Lantern Electric Coop|ND|hue@prairielantern.example||A16|variant
U30|Jan Wick|Buyer|Coral Bend Seafood|TX|jan@webmail.example||A17|variant, free email
U31|Ty Moon|Diver|Coral Bend Scuba|TX|ty@bendscuba.example||NEW|look-alike
U32|Val Penn|Engineer|Keldstone Valves|PA|val@keldstone.example||A18|variant
U33|Ike Dunn|Mason|Keldstone Masonry|PA|ike@keldmasonry.example||NEW|look-alike
U34|Roz Blue|Installer|First Ember Solar Energy|NV|roz@firstember.example||A19|variant
U35|Sid Cole|Broker|Granite Wren Insurance Agcy|NH|sid@granitewren.example||A20|variant
U36|Nan Ford|Manager|Baywick Boat Rentals|FL|nan@baywick.example||NEW|separate company, shared domain
U37|Lee Park|Nurse|Twin Alders Hospital|MO|lee@twinalders.example||A22|variant
U38|Max Orr|Pharmacist|Twin Alders Pharmacy|MO|max@alderspharmacy.example||NEW|look-alike
U39|Amy Voss|Associate|Hollis Verane|GA|amy@hollisverane.example||A23|variant
U40|Jed Pike|Cleaner|Ever Green Office Cleaning|WA|jed@evergreenclean.example||NEW|look-alike
""".strip().splitlines()
acc = list(csv.DictReader(open("../accounts.csv")))
with open("accounts.csv","w",newline="") as f:
    w = csv.writer(f); w.writerow(["account_id","name","state","domain"]); [w.writerow([a["account_id"],a["name"],a["state"],D[a["account_id"]]+".example"]) for a in acc]
with open("records.csv","w",newline="") as a, open("answer_key.csv","w",newline="") as b:
    wa, wb = csv.writer(a), csv.writer(b); wa.writerow(["id","name","title","company","state","phone","email"]); wb.writerow(["id","account","why"])
    for l in R:
        x, k = l.split("||"); i,n,t,c,s,e = x.split("|"); wa.writerow([i,n,t,c,s,"",e]); wb.writerow([i]+k.split("|"))
print(len(R))
