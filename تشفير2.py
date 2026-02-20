# ================== IMPORTS ==================
import os, sys, time, marshal, base64, zlib, getpass, pyfiglet, py_compile

R="\033[1;31m"; G="\033[1;32m"; B="\033[94m"
Y="\033[1;33m"; C="\033[96m"; W="\033[0m"

print(R + pyfiglet.figlet_format("Source Eva"))

def slow(t):
    for c in t+"\n":
        sys.stdout.write(c); sys.stdout.flush(); time.sleep(0.02)

slow(G+"< Encrypt your software to protect your rights >")

print(B+"""
[1] Marshal
[2] PYC
[3] Base64
[4] EVA BLACK (Ultra Protection)
""")

try:
    EN = int(input(Y+"اختـر -> "+W))
except:
    sys.exit()

print(R+"-"*40)

if EN == 4:
    K1 = "@ev111a"
    K2 = 19

    file = input("أدخل مسار الملف: ").strip()
    if not os.path.isfile(file):
        print("❌ الملف غير موجود"); sys.exit()

    src = open(file,"r",encoding="utf-8").read()

    s1=[]
    for i,c in enumerate(src):
        k=ord(K1[i%len(K1)])
        s1.append(chr((ord(c)^k)+((i+K2)%23)))
    s1="".join(s1)

    s2="".join(chr(ord(x)+1) for x in s1[::-1])
    s3=zlib.compress(s2.encode(),9)
    s4=base64.b85encode(s3)

    code=compile(f"_D={s4!r}","<eva>","exec")
    blob=marshal.dumps(code)

    out=os.path.splitext(file)[0]+"_black.py"

    with open(out,"w",encoding="utf-8") as f:
        f.write(f'''# EVA BLACK PROTECTION @ev111a
import marshal,base64,zlib,sys
if sys.gettrace(): sys.exit()
K1="{K1}"; K2={K2}
_blob={blob!r}
def _vm():
    ns={{}}
    exec(marshal.loads(_blob),ns)
    d=zlib.decompress(base64.b85decode(ns["_D"])).decode()
    d="".join(chr(ord(x)-1) for x in d)[::-1]
    o=[]
    for i,c in enumerate(d):
        k=ord(K1[i%len(K1)])
        o.append(chr((ord(c)-((i+K2)%23))^k))
    return "".join(o)
exec(_vm())
''')

    print(G+"✔ تم إنشاء الملف المحمي:")
    print(out)

# ================== MARSHAL ==================
elif EN == 1:
    f=input("اسم الملف: ")
    c=compile(open(f).read(),"","exec")
    d=marshal.dumps(c)
    with open("marshal_Eva.py","w") as o:
        o.write("import marshal\nexec(marshal.loads("+repr(d)+"))")
    print(G+"✔ Marshal Done")

# ================== PYC ==================
elif EN == 2:
    f=input("اسم الملف: ")
    py_compile.compile(f)
    print(G+"✔ PYC Created")

# ================== BASE64 ==================
elif EN == 3:
    f=input("اسم الملف: ")
    enc=base64.b64encode(open(f,"rb").read()).decode()
    with open("base64_Eva.py","w") as o:
        o.write(f"import base64,os\nx='{enc}'\nopen('.t.py','wb').write(base64.b64decode(x))\nos.system('python .t.py');os.remove('.t.py')")
    print(G+"✔ Base64 Done")

else:
    print(R+"خيار غير صالح")