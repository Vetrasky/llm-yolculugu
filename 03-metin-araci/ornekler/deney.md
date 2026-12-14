# Temperature deneyi (girdi_1.txt)

## temperature = 0

### Özet

Ana fikir: Süreç yönetimi, süreç tanımını, yaşam döngüsü durumlarını, zamanlayıcı algoritmalarını ve bağlam değiştirme maliyetini kapsar.

- Süreç, belleğe yüklenmiş ve CPU zamanı alan aktif varlık; program ise diskte duran pasif bir dosyadır. Her sürecin kendi adres alanı, program sayacı, yazmaçları ve yığını bulunur.  
- Bir süreç yaşam döngüsü beş durumdan oluşur: yeni (new), hazır (ready), çalışıyor (running), bekliyor (waiting) ve sonlandı (terminated). Hazır durumdaki süreç CPU atanmasını bekler; çalışan süreç G/Ç başlatırsa bekleme durumuna geçer, işlem bitince tekrar hazır kuyruğa girer.  
- CPU zamanlayıcısı (scheduler) hazır kuyruğundaki süreçlerden hangisinin çalışacağını seçer. Başlıca algoritmalar: FCFS (ilk gelen ilk hizmet alır), SJF (en kısa iş önce), öncelik tabanlı zamanlama ve Round Robin.  
- Round Robin’de her sürece sabit bir zaman dilimi (time quantum) verilir; süre dolunca süreç kuyruğun sonuna atılır. Zaman dilimi çok küçükse bağlam değiştirme maliyeti artar, çok büyükse algoritma FCFS’e benzer.  
- Bağlam değiştirme, CPU’nun bir süreçten diğerine geçerken eski sürecin durumunu PCB’ye (Process Control Block) kaydetmesi ve yenisinin durumunu yüklemesidir; bu sürede yararlı iş yapılmaz, saf ek yüktür.

### Yaratıcı yazım

İlkbaharın serin sabahında, “Yeni” adlı genç bir program, diskin tozlu raflarından çıkarak hafızanın sıcak kucağına yerleşti; gözleri hâlâ “ready” kuyruğunun ışıklı tabelasına takılmıştı. CPU zamanlayıcısı, bir şef gibi, ona bir “time quantum” dilimi uzattı ve “running” sahnesinde kod satırları bir melodi gibi çalmaya başladı. Aniden bir G/Ç isteği geldi ve “waiting” odasına çekildi; o sırada diğer süreçler sıraya girip, “Round Robin” dansının ritmiyle bir bir sahneye çıktı. Sonunda, tüm görevlerini eksiksiz tamamlayan “Yeni”, gururla “terminated” perdesini indirdi ve PCB’si, bir hatıra defteri gibi hafızada saklandı.

## temperature = 0.5

### Özet

Ana fikir: Süreç yönetimi, bir programın belleğe yüklenip CPU zamanı alarak beş durumdan geçmesi ve scheduler algoritmalarıyla zamanlandırılması sürecini kapsar.

- Süreç, belleğe yüklenmiş ve CPU zamanı alan aktif varlık olup, kendi adres alanı, program sayacı (program counter), yazmaçları ve yığını (stack) içerir; program ise diskte duran pasif bir dosyadır.  
- Bir sürecin yaşam döngüsü yeni (new), hazır (ready), çalışıyor (running), bekliyor (waiting) ve sonlandı (terminated) olmak üzere beş durumdan oluşur.  
- Hazır durumundaki süreç CPU'nun kendisine atanmasını bekler; çalışan süreç bir G/Ç işlemi başlatırsa bekleme durumuna geçer ve işlem bitince tekrar hazır kuyruğa girer.  
- CPU zamanlayıcısı (scheduler) hazır kuyruğundaki süreçlerden hangisinin çalışacağını seçer; başlıca algoritmalar FCFS (ilk gelen ilk hizmet alır), SJF (en kısa iş önce), öncelik tabanlı zamanlama ve Round Robin'dir.  
- Round Robin'de her sürece sabit bir zaman dilimi (time quantum) verilir; süre dolunca süreç kuyruğun sonuna atılır, zaman dilimi çok küçükse bağlam değiştirme maliyeti artar, çok büyükse algoritma FCFS'e benzer.  
- Bağlam değiştirme, CPU'nun bir süreçten diğerine geçerken eski sürecin durumunu PCB'ye (Process Control Block) kaydetmesi ve yenisinin durumunu yüklemesiyle gerçekleşir; bu sürede yararlı iş yapılmaz, saf ek yüktür.

### Yaratıcı yazım

CPU’nun gölgesinde saklı bir şehir vardı; burada her ev bir program, ama yalnızca kapılarını açanlar gerçek sakinlerdi. Yeni doğan bir süreç, ışık hızıyla “hazır” kuyruğuna koştu, ama bir G/Ç rüzgarı estiğinde “bekliyor” çadırına çekildi, ardından tekrar “çalışıyor” sahnesine döndü. Şehrin yöneticisi Scheduler, bir çark gibi dönerek her eve eşit zaman dilimi—time quantum—verdi, bazen bir evin kapısı çabuk kapanıp sonuna kadar beklemezken, bazen de çark yavaşça dönüp FCFS’in eski melodisini çalar. Her geçişte, eski evin anılarını PCB adlı bir deftere kaydeder, yeni evin anahtarını ise anında takar; bu sessiz ritüel, şehrin hiç durmadan nefes almasını sağlar. Ve böylece, bağlam değişiminin ince tozu, bir yandan yük gibi görünse de, şehrin sonsuz döngüsünün gizli şarkısı olur.

## temperature = 1

### Özet

Ana fikir: İşletim sistemlerinde süreç yönetimi, süreçlerin tanımı, yaşam döngüsü durumları, zamanlayıcı algoritmaları ve bağlam değiştirme mekanizmasını kapsar.

- Süreç, belleğe yüklenmiş ve CPU zamanı alan aktif programdır; her sürecin ayrı adres alanı, program sayacı, yazmaçları ve yığını bulunur.  
- Bir sürecin yaşam döngüsü yeni, hazır, çalışıyor, bekliyor ve sonlandı olmak üzere beş durumdan geçer; hazır durumdaki süreç CPU tahsisini bekler.  
- Çalışan süreç bir G/Ç işlemi başlatırsa bekleme durumuna geçer; G/Ç tamamlandığında süreç tekrar hazır kuyruğuna eklenir.  
- CPU zamanlayıcısı, hazır kuyruğundaki süreçlerden hangisinin çalışacağını seçer; yaygın algoritmalar FCFS, SJF, öncelik tabanlı ve Round Robin’tir.  
- Round Robin’da her sürece sabit bir zaman dilimi (time quantum) verilir; süre dolunca süreç kuyruğun sonuna taşınır; zaman dilimi çok küçükse bağlam değiştirme maliyeti artar, çok büyükse FCFS’e benzer.  
- Bağlam değiştirme, CPU’nun bir süreçten diğerine geçerken eski sürecin durumunu PCB’ye kaydetmesi ve yenisinin durumunu yüklemesidir; bu sürede yararlı iş yapılmaz, saf ek yüktür.

### Yaratıcı yazım

İşlemci şehrinin kalabalık meydanında, yeni doğmuş bir program yavrusu “Ready” kuyruğunda diğerlerinin gölgesinde sessizce beklerken, bir zamanlayıcı büyücü (scheduler) onu eline alıp “Running” sahnesine çıkardı; ışıklar yanıp sönüyor, komutlar bir melodide akıyordu. Ancak bir G/Ç perişi aniden belirdi ve yavruyu “Waiting” gölgesine sürükledi; perişi bitince, büyücü onu yine kuyruğun sonuna atıp “Round Robin” ritmiyle bir zaman dilimi (time quantum) verdi. Her geçişte, büyücünün asası PCB adlı bir parşömene sürecin hatırasını kazıyıp, yeni sahnenin sahnesini açıyordu; bu sihirli bağlam değişimi (context switch) şehrin sessiz bir suskunluğunda yankılanıyordu. Sonunda, tüm görevlerini tamamlayan kahraman, “Terminated” ışıkları altında gökyüzüne yükselip, bir sonraki döngünün efsanesine dönüşmüştü.

