# Temperature deneyi (girdi_1.txt)

## temperature = 0

### Özet

Ana fikir: Süreç yönetiminde süreç tanımı, yaşam döngüsü durumları, zamanlayıcı algoritmaları ve bağlam değiştirme maliyeti açıklanmıştır.

- Süreç, belleğe yüklenmiş, CPU zamanı alan aktif varlık olup kendi adres alanı, program sayacı, yazmaçları ve yığınına sahiptir.  
- Bir sürecin yaşam döngüsü beş durumdan oluşur: yeni (new), hazır (ready), çalışıyor (running), bekliyor (waiting) ve sonlandı (terminated).  
- Hazır durumundaki süreç CPU'nun kendisine atanmasını bekler; çalışan süreç bir G/Ç işlemi başlatırsa bekleme durumuna geçer ve işlem bitince tekrar hazır kuyruğuna girer.  
- CPU zamanlayıcısı (scheduler) hazır kuyruğundaki süreçlerden hangisinin çalışacağını seçer; başlıca algoritmalar FCFS, SJF, öncelik tabanlı zamanlama ve Round Robin'dir.  
- Round Robin'de her sürece sabit bir zaman dilimi (time quantum) verilir; süre dolunca süreç kuyruğun sonuna atılır; zaman dilimi çok küçükse bağlam değiştirme maliyeti artar, çok büyükse algoritma FCFS'e benzer.  
- Bağlam değiştirme, CPU'nun bir süreçten diğerine geçerken eski sürecin durumunu PCB'ye kaydetmesi ve yenisinin durumunu yüklemesidir; bu sürede yararlı iş yapılmaz ve saf ek yüktür.

### Yaratıcı yazım

İlkbaharın serin sabahında, “Yeni” adlı genç bir program, diskin tozlu raflarından çıkarak hafızanın sıcak kucağına yerleşti; gözleri hâlâ bir “ready” kuyruğunun ışıklarıyla parlıyordu. Birden CPU’nun davetkar sesiyle “running” sahnesine adım attı ve kodları dans ederken, aniden bir G/Ç isteğiyle “waiting” köşesine çekildi; orada, veri akışının melodisi ona bir sonraki adımı hatırlattı. Veri geldiğinde, “ready” kuyruğunun sonuna sıçradı ve zaman dilimlerinin dönen çarkı—Round Robin—onu bir anlığına sahne ışıklarından uzaklaştırdı. Sonunda, tüm bağlam değişikliklerinin ardından, “terminated” perdesi yavaşça indi ve “Yeni”nin hatırası, PCB’sinde saklı bir efsane olarak sistemin hafızasında yankılandı.

## temperature = 0.5

### Özet

Ana fikir: Süreç yönetimi, süreçlerin tanımını, yaşam döngüsünü, zamanlayıcı algoritmalarını ve bağlam değiştirme maliyetini kapsar.

- Süreç, belleğe yüklenmiş ve CPU zamanı alan aktif programdır; kendi adres alanı, program sayacı, yazmaçları ve yığını bulunur.  
- Süreç yaşam döngüsü beş durumdan oluşur: yeni, hazır, çalışıyor, bekliyor, sonlandı; hazır durumda CPU atanmasını bekler, G/Ç başlatırsa bekleme durumuna geçer ve işlem bitince tekrar hazır kuyruğa döner.  
- CPU zamanlayıcısı (scheduler) hazır kuyruğundaki süreçlerden hangisinin çalışacağını seçer; temel algoritmalar FCFS, SJF, öncelik tabanlı zamanlama ve Round Robin’dir.  
- Round Robin’da her sürece sabit bir zaman dilimi (time quantum) verilir; zaman dilimi dolunca süreç kuyruğun sonuna eklenir; dilim çok küçükse bağlam değiştirme maliyeti artar, çok büyükse algoritma FCFS’e benzer.  
- Bağlam değiştirme (context switch), CPU’nun bir süreçten diğerine geçerken eski sürecin durumunu PCB’ye (Process Control Block) kaydetmesi ve yenisinin durumunu yüklemesidir; bu sürede yararlı iş yapılmaz, saf ek yüktür.

### Yaratıcı yazım

Karanlık bir veri odasında, bir program diskin derinliklerinden uyanıp “Yeni” kıyafetiyle kendini tanıttı; ama asıl macerası, CPU’nun gözünden bir “Hazır” kuyruğunda sıraya girdiğinde başladı. Zamanın çarkı dönerken, birden “Çalışıyor” anına ulaşan kahraman, bir G/Ç kapısı açıp “Bekliyor” diyarına geçip, orada bir dosya perisiyle sohbet ederken saatler uzadı. Peri, ona bir “time quantum” ikram etti ve kahraman, “Round Robin” ritmiyle kuyruğun sonuna doğru süzülerek yeniden “Hazır” olmanın ne demek olduğunu öğrendi. Sonunda, bir bağlam değişikliğiyle eski anılarını PCB’sine kaydeden kahraman, “Sonlandı” sahnesine adım atarken, izleyiciler hâlâ CPU’nun gizli melodisini dinlemeye devam etti.

## temperature = 1

### Özet

Ana fikir: Süreç yönetimi, bir programın aktif yürütülmesi, yaşam döngüsü, zamanlayıcı algoritmaları ve bağlam değiştirme maliyetini kapsar.

- Süreç, belleğe yüklenmiş, CPU zamanı alan aktif varlık olup adres alanı, program sayacı, yazmaçları ve yığını içerir.  
- Süreç yaşam döngüsü beş durumdan oluşur: yeni (new), hazır (ready), çalışıyor (running), bekliyor (waiting) ve sonlandı (terminated); hazırda CPU atanmasını bekler, G/Ç işlemi başlatınca bekleme durumuna geçer, işlem bitince tekrar hazır kuyruğa girer.  
- CPU zamanlayıcısı (scheduler) hazır kuyruğundaki süreçlerden çalışacak olanı seçer; kullanılan başlıca algoritmalar FCFS, SJF, öncelik tabanlı zamanlama ve Round Robin'dir.  
- Round Robin’da her sürece sabit bir zaman dilimi (time quantum) verilir; zaman dilimi dolunca süreç kuyruğun sonuna konur; zaman dilimi çok küçükse bağlam değiştirme maliyeti artar, çok büyükse algoritma FCFS’e benzer.  
- Bağlam değiştirme (context switch), CPU’nun bir süreçten diğerine geçerken eski sürecin durumunu PCB’ye (Process Control Block) kaydedip yenisinin durumunu yüklemesidir; bu sırada faydalı iş yapılmaz, saf ek yüktür.

### Yaratıcı yazım

İşlemci’nin soğuk odasında, eski bir diskin tozlu rafından yeni bir program çaldı; bir anda bellek sokaklarına fırlayarak “yaşama” başladı. İlk başta “Yeni” kıyafetiyle yürüyen süreç, Ready kuyruğunda diğer umutlu adaylarla sıraya girdi; zamanlayıcı ise adeta bir kapı bekçisi, kimine FCFS, kimine Round‑Robin’in bir “time quantum” ikramı sundu. Çalışırken bir G/Ç kapısını araladığında, bir an için “Waiting” odasına çekildi; kapı kapanınca tekrar Ready’in sıcak koltuğuna döndü, bir sonraki konteks geçişinde PCB’si eski bir anı defteri gibi kaydedildi. Sonunda bütün döngüler tamamlandı ve süreç, “Terminated” sahnesinde sahneden çekildi; ama ardında bıraktığı iz, yeni bir programın doğuşunu bekleyen bir sonraki “Yeni”yi heyecanla kucakladı.

