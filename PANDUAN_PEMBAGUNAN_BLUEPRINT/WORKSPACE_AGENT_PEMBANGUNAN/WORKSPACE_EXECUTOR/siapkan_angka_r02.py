"""Registry contoh rasional dan acuan keluarga solusi Buku 07; tidak menulis Blueprint."""
import json
from pathlib import Path
from fractions import Fraction

DATA = Path(__file__).resolve().parent / 'Data Hasil Riset/RISET_CABANG_ALJABAR/RUMPUN_02_ALJABAR_LINIER'
cases = []

def case(name, refs, A, b, rank, particular=None, directions=None, consistent=True, rejected=None):
    cases.append({'id': f'07-N{len(cases)+1:03}', 'nama': name, 'lokasi': refs,
                  'A': A, 'b': b, 'rank_A': rank, 'konsisten': consistent,
                  'partikular': particular, 'arah': directions or [], 'kandidat_ditolak': rejected or []})

case('dua variabel unik', ['1C','2A','3A–F','5A–B','5F','6A–E'], [[1,1],[2,-1]], [3,3],2,[2,1], rejected=[[1,2]])
case('redundan', ['1D–E'], [[1,1],[2,2]],[2,4],1,[2,0],[[-1,1]])
case('konflik satu ruas kanan', ['1E','10B','18C'], [[1,1],[2,2]],[2,5],1,consistent=False)
case('garis berhimpit', ['2B'], [[1,2],[2,4]],[4,8],1,[4,0],[[-2,1]])
case('garis sejajar', ['2B'], [[1,2],[2,4]],[4,9],1,consistent=False)
case('dua bidang', ['2C'], [[1,1,1],[1,-1,0]],[3,1],2,[2,1,0],[['-1/2','-1/2',1]])
case('bidang ketiga redundan', ['2D'], [[1,1,1],[1,-1,0],[2,0,1]],[3,1,4],2,[2,1,0],[['-1/2','-1/2',1]])
case('identitas tanpa tambahan', ['2E'], [[1,1],[0,0]],[2,0],1,[2,0],[[-1,1]])
case('kontradiksi degenerat', ['2E','4E'], [[1,1],[0,0]],[2,1],1,consistent=False)
case('pertukaran kolom', ['3F'], [[1,2],[-1,1]],[5,1],2,[1,2])
case('pivot melewati kolom pertama', ['4D'], [[0,1,2],[0,0,1]],[3,1],2,[0,1,1],[[1,0,0]])
case('eliminasi tiga variabel', ['5C–E'], [[1,1,1],[2,-1,1],[1,2,-1]],[6,3,2],3,[1,2,3])
case('RREF parametrik', ['6D','7A–B','7D','7F','9A–B'], [[1,0,2],[0,1,-1]],[3,1],2,[3,1,0],[[-2,1,1]])
case('satu kendala dua parameter', ['7C','7E','9F'], [[1,1,1]],[2],1,[2,0,0],[[-1,1,0],[-1,0,1]])
case('homogen dua variabel', ['8B'], [[1,2]],[0],1,[0,0],[[-2,1]])
case('homogen tiga variabel', ['8C–E'], [[1,1,1]],[0],1,[0,0,0],[[-1,1,0],[-1,0,1]])
case('afin sederhana', ['9C–E','18B','18F'], [[1,1]],[2],1,[2,0],[[-1,1]])
case('sistem tinggi konsisten', ['10C'], [[1,1],[1,-1],[2,0]],[3,1,4],2,[2,1])
case('persamaan kolom', ['11A–C'], [[1,2],[0,1],[1,0]],[4,1,2],2,[2,1])
case('dua representasi kolom', ['11D–F','13C','13E','18E'], [[1,2],[2,4]],[3,6],1,[3,0],[[-2,1]])
case('b tidak tercapai', ['13C'], [[1,2],[2,4]],[3,7],1,consistent=False)
case('ruas kanan kedua', ['13A–B'], [[1,1],[1,-1]],[1,3],2,[2,-1])
case('superposisi', ['13D'], [[1,1],[1,-1]],[4,4],2,[4,0])
case('campuran massa', ['14A–B','14F'], [[1,1],['1/5','1/2']],[10,'16/5'],2,[6,4])
case('campuran tidak layak', ['14C'], [[1,1],['1/5','1/2']],[10,8],2,[-10,20])
case('tiga produk', ['14D'], [[1,1,1],[2,1,1],[1,2,1]],[6,7,8],3,[1,2,3])
case('pengukuran total konflik', ['14E'], [[1,1],['1/5','1/2'],[2,2]],[10,'16/5',21],2,consistent=False)
case('dua aliran', ['15B'], [[1,1]],[10],1,[0,10],[[1,-1]])
case('suplai tidak seimbang', ['15D'], [[1],[1]],[5,6],1,consistent=False)
case('sirkulasi segitiga', ['15E'], [[1,-1,0],[0,1,-1],[-1,0,1]],[0,0,0],2,[0,0,0],[[1,1,1]])
case('koefisien interpolasi', ['16A–B'], [[1,0,0],[1,1,1],[1,2,4]],[1,3,7],3,[1,1,1])
case('titik interpolasi konflik', ['16C'], [[1,1,1],[1,1,1]],[3,4],1,consistent=False)
case('keluarga interpolan', ['16D'], [[1,0,0],[1,1,1]],[1,3],2,[1,2,0],[[0,-1,1]])
case('pengukuran keempat cocok', ['16E'], [[1,0,0],[1,1,1],[1,2,4],[1,3,9]],[1,3,7,13],3,[1,1,1])
case('pengukuran keempat konflik', ['16E'], [[1,0,0],[1,1,1],[1,2,4],[1,3,9]],[1,3,7,14],3,consistent=False)
case('pivot kecil bukan nol', ['17C'], [['1/1000',1],[1,1]],[1,2],2,['1000/999','998/999'])
case('hampir redundan', ['17D'], [[1,1],[2,'2001/1000']],[2,'4001/1000'],2,[1,1])
case('data dua ukuran berbeda', ['17E'], [[1],[1]],[1,'11/10'],1,consistent=False)
case('tugas tinggi unik', ['19A'], [[1,1],[2,-1],[3,0]],[4,2,6],2,[2,2])
case('tugas tinggi konflik', ['19A'], [[1,1],[2,-1],[3,0]],[4,2,7],2,consistent=False)
case('tugas lebar', ['19B'], [[1,0,1,0],[0,1,0,1]],[2,3],2,[2,3,0,0],[[-1,0,1,0],[0,-1,0,1]])
case('tugas aliran', ['19D'], [[1,1,0],[0,1,-1]],[12,5],2,[7,5,0],[[-1,1,1]])
case('tugas interpolasi', ['19E'], [[1,0,0],[1,1,1],[1,2,4],[1,3,9]],[2,4,8,14],3,[2,1,1])
case('tugas interpolasi konflik', ['19E'], [[1,0,0],[1,1,1],[1,2,4],[1,3,9]],[2,4,8,15],3,consistent=False)
case('sertifikat kombinasi', ['19F'], [[1,1,1],[1,-1,1],[2,0,2]],[1,2,4],2,consistent=False)

# Source examples are separate from locally authored Blueprint exercises.
case('cek silang Purdue Example 2.5.1', ['R02-S3'], [[3,-2,2],[1,-2,1],[2,-1,-2]],[9,5,-1],3,[1,-1,2])
case('cek silang Purdue Example 2.5.2', ['R02-S3'], [[1,2,-1],[2,5,-1],[1,3,2]],[1,3,6],3,[5,-1,2])
case('cek silang Gatech bentuk vektor homogen', ['R02-S2'], [[1,0,-8,-7],[0,1,4,3],[0,0,0,0]],[0,0,0],2,[0,0,0,0],[[8,-4,1,0],[7,-3,0,1]])

# Parameter branches are explicitly sampled; the authored reduction supplies the general proof.
for a in [-2,0,1,2,3]:
    if a != 1:
        y = Fraction(1, a-1); x = 1-y
        case(f'parameter ruas 2 a={a}', ['12A–B','12F'], [[1,1],[1,a]],[1,2],2,[str(x),str(y)])
    else:
        case('parameter ruas 2 singular', ['12B'], [[1,1],[1,1]],[1,2],1,consistent=False)
    case(f'pivot ditukar a={a}', ['12E'], [[a,1],[1,0]],[1,2],2,[2,1-2*a])
    if a == 1:
        case('parameter ruas a singular', ['12C','18D'], [[1,1],[1,a]],[1,a],1,[1,0],[[-1,1]])
    else:
        case(f'parameter ruas a a={a}', ['12C'], [[1,1],[1,a]],[1,a],2,[0,1])
for a,b in [(2,3),(1,1),(1,2)]:
    if a!=1:
        y=Fraction(b-1,a-1)
        case(f'dua parameter {a},{b}', ['12D'], [[1,1],[1,a]],[1,b],2,[str(1-y),str(y)])
    elif b==1:
        case('dua parameter tak hingga', ['12D'], [[1,1],[1,1]],[1,1],1,[1,0],[[-1,1]])
    else:
        case('dua parameter kosong', ['12D'], [[1,1],[1,1]],[1,b],1,consistent=False)
for a,b in [(1,3),(0,2),(0,3),(-2,6)]:
    if a:
        y=Fraction(b-2,a)
        case(f'tugas parameter {a},{b}', ['19C'], [[1,1],[1,1+a]],[2,b],2,[str(2-y),str(y)])
    elif b==2:
        case('tugas parameter tak hingga', ['19C'], [[1,1],[1,1]],[2,2],1,[2,0],[[-1,1]])
    else:
        case('tugas parameter kosong', ['19C'], [[1,1],[1,1]],[2,b],1,consistent=False)

(DATA / 'contoh_angka_07.json').write_text(json.dumps({'metode':'Semua pecahan disimpan sebagai string rasional, dihitung dengan fractions.Fraction; tanpa pembulatan. Registry ini mencakup sistem acuan dan cabang contoh yang diuji, bukan klaim seluruh pembuktian matematika sudah otomatis diverifikasi.', 'kasus':cases}, ensure_ascii=False, indent=2) + '\n')
print('Registry:', len(cases), 'kasus sistem')
