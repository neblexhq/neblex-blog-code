"""Invented records and the hand-written answer key. Written before any matching code.
Columns: id|split|name|title|company|state|phone|email || account|level|phone|state|email_ok|plausible"""
import csv
R = """
T01|tune|Dana Whitlock|CFO|Tarnwick Trading, Inc.|Ohio|(614) 555-0101|dana.whitlock@tarnwick.example||A01|executive|+16145550101|OH|1|1
T02|tune|Luis Ortega|Warehouse Manager|Blue Marlowe Logistics|WA|206.555.0102|lortega@bluemarlow.example||A02|manager|+12065550102|WA|1|1
T03|tune|Priya Nair|Office Mgr|Cedar Vane Dental|Iowa|515 555 0103|priya@cedarvane.example||A03|manager|+15155550103|IA|1|1
T04|tune|Tom Becker|Owner|Pelbrook Roofing|colorado|303-555-0104|tom@pellbrook.example||A04|executive|+13035550104|CO|1|1
T05|tune|Ann Cho|Head Brewer|Summit Quill Brewery|CO|7205550105|ann@summitquill.example||A05|staff|+17205550105|CO|1|1
T06|tune|Greg Paulsen|Site Foreman|Summit Quill Construction|CO|303-555-0106|greg@sqbuild.example||A06|staff|+13035550106|CO|1|1
T07|tune|Asdf Asdf|asdf|asdf|XX|123|asdf@asdf||NEW|unknown|INVALID|INVALID|0|0
T08|tune|Rita Solano|VP Operations|Orlen Lakes Packaging|Mich.|313-555-0108|rita@orlenpack.example||A07|vp|+13135550108|MI|1|1
T09|tune|Ken Ito|Buyer|Orlen Lakes Paper|MI|313-555-0109|ken@orlenpaper.example||A08|staff|+13135550109|MI|1|1
T10|tune|Mickey Mouse|CEO|Disneyland Fan Club|FL|407-555-0110|mickey@mouse.example||NEW|executive|+14075550110|FL|1|0
T11|tune|Sara Lind|Practice Owner|Fennel St Vet Clinic|Vermont|802-555-0111|sara@fennelvet.example||A09|executive|+18025550111|VT|1|1
T12|tune|Omar Haddad|Director of Purchasing|Iron Moor Machine Works|PA|412-555-0112|omar@ironmoor.example||A10|director|+14125550112|PA|1|1
T13|tune|Jill Frost|Branch Manager|STCU|TN|615-555-0113|jfrost@silverthrush.example||A11|manager|+16155550113|TN|1|1
T14|tune|Ben Adler|Sales Rep|Harrow Creek Medical|MA|617-555-0114|ben@harrowcreek.example||NEW|staff|+16175550114|MA|1|1
T15|tune|Nadia Petrova|Fleet Supervisor|Lone Juniper Fleet Svcs|Texas|512-555-0115|nadia@lonejuniper.example||A13|manager|+15125550115|TX|1|1
T16|tune|Carl Voss|Journeyman Electrician|Red Fallow Electric|AZ|602-555-0116|carl@redfallow.example||A14|staff|+16025550116|AZ|1|1
T17|tune|Elena Ruiz|Superintendent|Mapleden Schools|OR|503-555-0117|eruiz@mapleden.example||A15|executive|+15035550117|OR|1|1
T18|tune|Paul Dietz|Head of Finance|Quarrystone Bakery|NY|212-555-0118|paul@quarrystone.example||NEW|director|+12125550118|NY|1|1
T19|tune|Test User|Tester|Test Company|CA|415-555-0119|test@test.example||NEW|unknown|+14155550119|CA|1|0
T20|tune|Grace Kim|Chief of Staff|First Ember Solar|Nevada|702-555-0120|grace@firstember.example||A19|director|+17025550120|NV|1|1
S01|test|Marcus Bell|President|TARNWICK TRADING INC|OH|614 555 0121|marcus@tarnwick.example||A01|executive|+16145550121|OH|1|1
S02|test|Helen Strand|Controller|Tarnwick Trading Co.|Ohio|+1 614 555 0122|helen@tarnwick.example||A01|director|+16145550122|OH|1|1
S03|test|Joe Pike|Dispatcher|Blue Marlow Freight|Washington|206-555-0123|joe@bluemarlow.example||A02|staff|+12065550123|WA|1|1
S04|test|Ivy Chen|VP Logistics|Blue Marlow Logistics|WA|(206)5550124|ivy@bluemarlow.example||A02|vp|+12065550124|WA|1|1
S05|test|Dr. Alan Roe|Dentist and Partner|Cedar Vain Dental Group|IA|515-555-0125|alan@cedarvane.example||A03|executive|+15155550125|IA|1|1
S06|test|Sue Marsh|Receptionist|Cedar Grove Dental Group|IA|515-555-0126|sue@cedargrove.example||NEW|staff|+15155550126|IA|1|1
S07|test|Rob Teller|Estimator|Pellbrook Roofing and Siding|Colo.|303-555-0127|rob@pellbrook.example||A04|staff|+13035550127|CO|1|1
S08|test|Kate Dunn|General Manager|Summit Quill Taproom|CO|720-555-0128|kate@summitquill.example||A05|director|+17205550128|CO|1|1
S09|test|Hank Orr|Owner/Operator|Summit Quill Homes & Remodeling|CO|303-555-0129|hank@sqbuild.example||A06|executive|+13035550129|CO|1|1
S10|test|Lena Wolf|Accounts Payable|Summit Quill|CO|303-555-0130|lena.wolf@webmail.example||UNSURE|staff|+13035550130|CO|1|1
S11|test|Deb Ames|Plant Manager|Orlen Lakes Pkg.|MI|313-555-0131|deb@orlenpack.example||A07|manager|+13135550131|MI|1|1
S12|test|Ray Kopp|Purchasing|Orlen Lakes Paper Supply Co|Michigan|313-555-0132|ray@orlenpaper.example||A08|staff|+13135550132|MI|1|1
S13|test|Mia Torres|Vet Tech|Fennel Street Animal Hospital|VT|802-555-0133|mia@fennelvet.example||A09|staff|+18025550133|VT|1|1
S14|test|Vic Stone|CNC Lead|Ironmoor Machineworks|Pennsylvania|412-555-0134|vic@ironmoor.example||A10|manager|+14125550134|PA|1|1
S15|test|Amy Beck|Head of Member Services|Silver Thrush CU|TN|615-555-0135|amy@silverthrush.example||A11|director|+16155550135|TN|1|1
S16|test|Noah Reed|SVP Lending|Silver Thrush Credit Union|Tenn.|615-555-0136|noah@silverthrush.example||A11|vp|+16155550136|TN|1|1
S17|test|Iris Vale|Rev Ops Lead|Harrowgate Bay Med Supply|MA|617-555-0137|iris@harrowgatebay.example||A12|manager|+16175550137|MA|1|1
S18|test|Donald Duck|Chief Quack Officer|Pond Inc|MA|617-555-0138|donald@pond.example||NEW|executive|+16175550138|MA|1|0
S19|test|Walt Finch|Mechanic|Lone Juniper Fleet|TX|512-555-0139|walt@lonejuniper.example||A13|staff|+15125550139|TX|1|1
S20|test|Jen Ochoa|People & Culture Director|Lone Juniper Coffee|TX|512-555-0140|jen@junipercoffee.example||NEW|director|+15125550140|TX|1|1
S21|test|Sam Pruitt|COO|Redfallow Electrical|Arizona|602-555-0141|sam@redfallow.example||A14|executive|+16025550141|AZ|1|1
S22|test|Beth Crane|Principal|Mapleden SD 4|Oregon|503-555-0142|beth@mapleden.example||A15|manager|+15035550142|OR|1|1
S23|test|Cole Barr|Lineman|Prairie Lantern Co-op|ND|701-555-0143|cole@prairielantern.example||A16|staff|+17015550143|ND|1|1
S24|test|Fay Lund|Member Relations Manager|Prairie Lantern Energy Coop.|N. Dakota|701-555-0144|fay@prairielantern.example||A16|manager|+17015550144|ND|1|1
S25|test|Gus Moreno|Buyer|Coral Bend Seafoods|TX|361-555-0145|gus@coralbend.example||A17|staff|+13615550145|TX|1|1
S26|test|Tess Boyd|Founder|Coral Reef Seafood Distributors|TX|361-555-0146|tess@coralreef.example||NEW|executive|+13615550146|TX|1|1
S27|test|Hal Jansen|Engineer|Keldstone Valve & Fitting|PA|412-555-014|hal@keldstone.example||A18|staff|INVALID|PA|1|1
S28|test|Zoe Grant|Marketing Coordinator|Kellstone Valve|PA|412-555-0148|zoe@keldstone.example||A18|staff|+14125550148|PA|1|1
S29|test|Eli Novak|Installer|1st Ember Solar|NV|702-555-0149|eli@firstember||A19|staff|+17025550149|NV|0|1
S30|test|Ruth Hale|Agency Principal|Granite Wren Insurance|NH|603-555-0150|ruth@granitewren.example||A20|executive|+16035550150|NH|1|1
S31|test|Qwerty Uiop|n/a|None|NH|603-555-0151|qwerty@uiop.example||NEW|unknown|+16035550151|NH|1|0
S32|test|Moe Santos|Banquet Captain|Baywick Catering|Florida|305-555-0152|moe@baywick.example||A21|staff|+13055550152|FL|1|1
S33|test|Nina Frey|Event Planner|Baywick Events|Fla|305-555-0153|nina@baywick.example||A21|staff|+13055550153|FL|1|1
S34|test|Dr. Ed Lowe|Chief Medical Officer|Twin Alders Hospital|MO|573-555-0154|ed@twinalders.example||A22|executive|+15735550154|MO|1|1
S35|test|Pam Ortiz|RN, Nurse Manager|Twin Alders Community Hosp|Missouri|573-555-0155|pam@twinalders.example||A22|manager|+15735550155|MO|1|1
S36|test|Jay Hollis|Managing Partner|Hollis Verane LLP|GA|404-555-0156|jay@hollisverane.example||A23|executive|+14045550156|GA|1|1
S37|test|Kim Sato|Paralegal|Hollis Verane Law Firm|Georgia|404-555-0157|kim.sato@@hollisverane.example||A23|staff|+14045550157|GA|0|1
S38|test|Abe Lincoln|President|United States of America|DC|202-555-0158|abe@whitehouse.example||NEW|executive|+12025550158|DC|1|0
S39|test|Lily Marsh|Crew Lead|Ever Glen Office Cleaning|WA|206-555-0159|lily@everglen.example||A24|manager|+12065550159|WA|1|1
S40|test|Max Boyle|Showroom Sales|Metrovale Flooring & Tile|Ill.|312-555-0160|max@metrovale.example||A25|staff|+13125550160|IL|1|1
""".strip().splitlines()
F = ["id","split","name","title","company","state","phone","email"]; K = ["account","level","phone","state","email_ok","plausible"]
with open("records.csv","w",newline="") as a, open("answer_key.csv","w",newline="") as b:
    wa, wb = csv.writer(a), csv.writer(b); wa.writerow(F); wb.writerow(["id"]+K)
    for l in R:
        x, k = l.split("||"); x, k = x.split("|"), k.split("|")
        assert len(x)==8 and len(k)==6, l
        wa.writerow(x); wb.writerow([x[0]]+k)
print(len(R),"records")
