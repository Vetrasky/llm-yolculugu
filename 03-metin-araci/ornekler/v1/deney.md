# Temperature deneyi (girdi_1.txt)

## temperature = 0

### Özet

Süreç yönetimi, bir programın çalıştırılması sırasında süreçlerin durumları, zamanlayıcı algoritmaları ve bağlam değiştirme maliyetini kapsar.  

- Süreç, belleğe yüklenmiş ve CPU zamanı alan aktif varlık; adres alanı, program sayacı, yazmaçları ve yığını bulunur.  
- Süreç yaşam döngüsü beş durumdan oluşur: yeni (new), hazır (ready), çalışıyor (running), bekliyor (waiting) ve sonlandı (terminated).  
- Hazır durumundaki süreç CPU atamasını bekler; G/Ç işlemi başlatan çalışan süreç bekleme durumuna geçer ve işlem bitince tekrar hazır kuyruğa girer.  
- CPU zamanlayıcısı (scheduler), hazır kuyruğundaki süreçlerden hangisinin çalışacağını seçer; temel algoritmalar: FCFS, SJF, öncelik tabanlı zamanlama ve Round Robin.  
- Round Robin’da her sürece sabit bir zaman dilimi (time quantum) verilir; zaman dilimi süresi çok küçükse bağlam değiştirme (context switch) maliyeti artar, çok büyükse algoritma FCFS’e benzer.  
- Bağlam değiştirme, CPU’nun bir süreçten diğerine geçerken eski sürecin durumunu PCB’ye (Process Control Block) kaydetmesi ve yenisinin durumunu yüklemesidir; bu sürede yararlı iş yapılmaz ve saf ek yüktür.

### Yaratıcı yazım

CPU’nun kalabalık bir otobüs durağında bekleyen süreçleri gördüğünü hayal et; her biri bir bilet (time quantum) alıp sıraya girer, “Ben önce gelirim!” diyen FCFS yolcusu, “Ben en kısa rotada gideceğim!” diye bağıran SJF yolcusu ve öncelik kartını göğsüne yapıştıran bir başka yolcu vardır. Otobüsün kapıları açıldığında, Round Robin şoförü bir saniyelik bir mola verir, ardından bir süreci otobüse alır, zaman dolunca onu kuyruğun sonuna bırakır ve bir sonraki yolcuyu çağırır. Bir süreç, yolculuk sırasında bir G/Ç durağında beklemeye zorlanınca, otobüs bir an durur, yolcular bir nefes alır ve ardından tekrar hareket eder. Şoför, her geçişte eski yolcunun kimliğini PCB defterine kaydeder, yeni yolcunun haritasını yükler; bu sessiz ritüel, yolculuğun hiç durmadan devam etmesini sağlar. Sonunda, tüm yolcular varış noktasına ulaştığında, otobüs boşalır ve “terminated” tabelası ışıldar; geride sadece bir sonraki maceranın izleri kalır.

## temperature = 0.5

### Özet

Süreç yönetimi, bir programın belleğe yüklenip CPU zamanı alarak çalışması, durum geçişleri ve zamanlayıcı algoritmalarını kapsar.  

- Süreç (process), belleğe yüklenmiş, CPU zamanı alan aktif varlık; program ise diskte duran pasif dosyadır.  
- Her sürecin kendi adres alanı, program sayacı (program counter), yazmaçları ve yığını (stack) bulunur.  
- Süreç yaşam döngüsü beş durumdan oluşur: yeni (new), hazır (ready), çalışıyor (running), bekliyor (waiting) ve sonlandı (terminated).  
- CPU zamanlayıcısı (scheduler), hazır kuyruğundaki süreçlerden hangisinin çalışacağını seçer; başlıca algoritmalar FCFS, SJF, öncelik tabanlı zamanlama ve Round Robin'dir.  
- Round Robin’da her sürece sabit bir zaman dilimi (time quantum) verilir; zaman dilimi çok küçükse bağlam değiştirme (context switch) maliyeti artar, çok büyükse algoritma FCFS’e benzer.  
- Bağlam değiştirme, CPU’nun bir süreçten diğerine geçerken eski sürecin durumunu PCB'ye (Process Control Block) kaydetmesi ve yenisinin durumunu yüklemesidir.  
- Bağlam değiştirme sürecinde yararlı iş yapılmaz; bu, saf ek yük oluşturur.

### Yaratıcı yazım

CPU’nun kalabalık bir tren istasyonunda bekleyen süreçler, her biri bir bilet (time quantum) alıp sıraya girer; yeni gelen bir program, “Yeni” tabelasının altında heyecanla beklerken, “Hazır” kuyruğunda yankılanan çanlar onları çağırır. Birden bir süreç, veri yolu köprüsünden geçerken G/Ç sinyali alır ve “Bekliyor” perdesi ardına çekilir, ardından geri döndüğünde “Çalışıyor” sahnesinde sahne ışıkları yanar. Zamanlayıcı, bir şef gibi en kısa işi (SJF) ya da önceliği yüksek olanı seçer, ama Round Robin’da herkes eşit bir dilim alır, birisi zamanını bitirince kuyruğun sonuna konur. Her geçişte PCB’ye kaydedilen anılar, bir sonraki sahneye geçişin sessiz bir senfonisi olur; sonunda tüm süreçler “Sonlandı” tabelasının altında ışıklarını söndürür, sahne boşalır ve yalnızca bir sonraki programın yankısı kalır.

## temperature = 1

### Özet

Süreç yönetimi, bir programın belleğe yüklenip CPU zamanı alarak çalıştığı, beş durumlu yaşam döngüsü ve zamanlayıcı algoritmalarıyla kontrol edilen bir sistemdir.

- Süreç (process), belleğe yüklenmiş, CPU zamanı alan aktif varlık; kendi adres alanı, program sayacı, yazmaçları ve yığını (stack) bulunur.  
- Süreç yaşam döngüsü beş durumdan oluşur: yeni (new), hazır (ready), çalışıyor (running), bekliyor (waiting) ve sonlandı (terminated).  
- Hazır durumundaki süreç CPU’nun kendisine atanmasını bekler; çalışan süreç bir G/Ç işlemi başlatırsa bekleme durumuna geçer, işlem bitince tekrar hazır kuyruğuna girer.  
- CPU zamanlayıcısı (scheduler), hazır kuyruğundaki süreçlerden hangisinin çalışacağını seçer.  
- Başlıca zamanlama algoritmaları: FCFS (ilk gelen ilk hizmet alır), SJF (en kısa iş önce), öncelik tabanlı zamanlama ve Round Robin.  
- Round Robin’da her sürece sabit bir zaman dilimi (time quantum) verilir; zaman dilimi dolunca süreç kuyruğun sonuna atılır; çok küçük zaman dilimi bağlam değiştirme (context switch) maliyetini artırır, çok büyükse algoritma FCFS’e benzer.  
- Bağlam değiştirme, CPU’nun bir süreçten diğerine geçerken eski sürecin durumunu PCB’ye (Process Control Block) kaydetmesi ve yenisinin durumunu yüklemesidir; bu sürede yararlı iş yapılmaz, saf ek yüktür.

### Yaratıcı yazım

Güneşin doğduğu sabah, bilgisayarın içindeki Minik süreç, yeni bir hayata uyanıp “ready” kuyruğunda kendini buldu; sabırsızca CPU’nun ona bir zaman dilimi (time quantum) uzatmasını bekliyordu. İlk işaret geldiğinde, Minik koşuya başladı, ama aniden bir G/Ç isteğiyle “waiting” odasına kapandı ve orada veri paketlerinin gelmesini izledi. Veri geldiğinde, tekrar “ready” sırasının sonuna kaydırıldı; Round‑Robin şarkıcıları ona bir tur daha verince, Minik bir an için “running” oldu ve görevini tamamlayıp “terminated” kapısına yürüdü. CPU’nun gözünden kaçmayan tek şey, her geçişte PCB’ye kaydedilen bir hatıra ve arada bir “context switch” adlı sessiz bir fısıltıydı. Böylece, bir süreç ömrü, bir öykünün döngüsü gibi, bir sonraki sıranın sesine kadar yankılanmaya devam etti.

