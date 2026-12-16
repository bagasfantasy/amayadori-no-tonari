#!/usr/bin/env python3
"""Build demo Chapter 1 VN Gahamama: satu file HTML, aset tertanam base64 webp."""
import base64, io, os, json
from PIL import Image

BASE = os.path.expanduser("~/workspace/mamagoto-project/vn-gahamama")
ASSETS = os.path.join(BASE, "assets")

def data_uri(path, max_w=1600, quality=82):
    im = Image.open(path)
    if im.width > max_w:
        im = im.resize((max_w, int(im.height * max_w / im.width)), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "WEBP", quality=quality, method=6)
    return "data:image/webp;base64," + base64.b64encode(buf.getvalue()).decode()

sprites = {}
for f in sorted(os.listdir(os.path.join(ASSETS, "sprites"))):
    if f.endswith(".png") and f not in ("sprite-berkaca.png","sprite-ngantuk.png","sprite-serius.png","sprite-yukata-teasing.png"):
        name = f[len("sprite-"):-len(".png")]
        sprites[name] = data_uri(os.path.join(ASSETS, "sprites", f), max_w=1150, quality=90)

bg_path = os.path.join(ASSETS, "bg-01-kafe-hujan.jpg")
if not os.path.exists(bg_path):
    bg_path = os.path.expanduser("~/workspace/mamagoto-project/keyframe-gahamama-kafe-modern.jpg")
cg_path = os.path.join(ASSETS, "cg-01-pertemuan.jpg")
if not os.path.exists(cg_path):
    cg_path = bg_path

def audio_uri(name):
    p = os.path.join(ASSETS, "audio", name)
    if not os.path.exists(p):
        return ""
    return "data:audio/mpeg;base64," + base64.b64encode(open(p, "rb").read()).decode()

title_path = os.path.join(ASSETS, "title-opening.jpg")
assets_js = json.dumps({"sprites": sprites, "bg": data_uri(bg_path), "cg": data_uri(cg_path),
                        "title": data_uri(title_path) if os.path.exists(title_path) else "",
                        "titles": {k: data_uri(os.path.join(ASSETS, f"title-{k}.jpg"))
                                   for k in ["manja","mama","distant"]
                                   if os.path.exists(os.path.join(ASSETS, f"title-{k}.jpg"))},
                        "rain": audio_uri("rain-loop.mp3"), "bgm": audio_uri("bgm-rainy-cafe.mp3"),
                        "cgs": {"cg01": data_uri(cg_path),
                                "pantai": data_uri(os.path.join(ASSETS,"cg-pantai.jpg")) if os.path.exists(os.path.join(ASSETS,"cg-pantai.jpg")) else "",
                                "sepayung": data_uri(os.path.join(ASSETS,"cg-sepayung.jpg")) if os.path.exists(os.path.join(ASSETS,"cg-sepayung.jpg")) else "",
                                "scene1": data_uri(os.path.join(ASSETS,"cg-scene1-hujan.jpg")) if os.path.exists(os.path.join(ASSETS,"cg-scene1-hujan.jpg")) else "",
                                "renovasi": data_uri(os.path.join(ASSETS,"cg-renovasi-kursi.jpg")) if os.path.exists(os.path.join(ASSETS,"cg-renovasi-kursi.jpg")) else "",
                                "makanMalam": data_uri(os.path.join(ASSETS,"cg-makan-malam.jpg")) if os.path.exists(os.path.join(ASSETS,"cg-makan-malam.jpg")) else "",
                                "pengakuan": data_uri(os.path.join(ASSETS,"cg-pengakuan.jpg")) if os.path.exists(os.path.join(ASSETS,"cg-pengakuan.jpg")) else "",
                                "dirawatBubur": data_uri(os.path.join(ASSETS,"cg-dirawat-bubur.jpg")) if os.path.exists(os.path.join(ASSETS,"cg-dirawat-bubur.jpg")) else "",
                                "keluarga": data_uri(os.path.join(ASSETS,"cg-keluarga.jpg")) if os.path.exists(os.path.join(ASSETS,"cg-keluarga.jpg")) else "",
                                "kursiKosong": data_uri(os.path.join(ASSETS,"cg-kursi-kosong.jpg")) if os.path.exists(os.path.join(ASSETS,"cg-kursi-kosong.jpg")) else "",
                                "festival": data_uri(os.path.join(ASSETS,"cg-festival-yukata.jpg")) if os.path.exists(os.path.join(ASSETS,"cg-festival-yukata.jpg")) else "",
                                "deptStore": data_uri(os.path.join(ASSETS,"cg-dept-store.jpg")) if os.path.exists(os.path.join(ASSETS,"cg-dept-store.jpg")) else "",
                                "genggamTangan": data_uri(os.path.join(ASSETS,"cg-genggam-tangan.jpg")) if os.path.exists(os.path.join(ASSETS,"cg-genggam-tangan.jpg")) else "",
                                "akuarium": data_uri(os.path.join(ASSETS,"cg-akuarium.jpg")) if os.path.exists(os.path.join(ASSETS,"cg-akuarium.jpg")) else "",
                                "rambutTerurai": data_uri(os.path.join(ASSETS,"cg-rambut-terurai.jpg")),
                                "ciumanPertama": data_uri(os.path.join(ASSETS,"cg-ciuman-pertama.jpg")) if os.path.exists(os.path.join(ASSETS,"cg-ciuman-pertama.jpg")) else "",
                                "lamaran": data_uri(os.path.join(ASSETS,"cg-lamaran.jpg")) if os.path.exists(os.path.join(ASSETS,"cg-lamaran.jpg")) else "",
                                "pernikahan": data_uri(os.path.join(ASSETS,"cg-pernikahan.jpg")) if os.path.exists(os.path.join(ASSETS,"cg-pernikahan.jpg")) else "",
                                "pagiDapur": data_uri(os.path.join(ASSETS,"cg-pagi-dapur.jpg")) if os.path.exists(os.path.join(ASSETS,"cg-pagi-dapur.jpg")) else "",
                                "kabarHamil": data_uri(os.path.join(ASSETS,"cg-kabar-hamil.jpg")) if os.path.exists(os.path.join(ASSETS,"cg-kabar-hamil.jpg")) else "",
                                "keluargaBayi": data_uri(os.path.join(ASSETS,"cg-keluarga-bayi.jpg")) if os.path.exists(os.path.join(ASSETS,"cg-keluarga-bayi.jpg")) else "",
                                "resepsi": data_uri(os.path.join(ASSETS,"cg-resepsi.jpg")) if os.path.exists(os.path.join(ASSETS,"cg-resepsi.jpg")) else "",
                                "ketemuYui": data_uri(os.path.join(ASSETS,"cg-ketemu-yui.jpg")) if os.path.exists(os.path.join(ASSETS,"cg-ketemu-yui.jpg")) else "",
                                "pesanTerhapus": data_uri(os.path.join(ASSETS,"cg-pesan-terhapus.jpg")) if os.path.exists(os.path.join(ASSETS,"cg-pesan-terhapus.jpg")) else "",
                                "makanBertiga": data_uri(os.path.join(ASSETS,"cg-makan-bertiga.jpg")),
                                "ultahMama": data_uri(os.path.join(ASSETS,"cg-ultah-mama.jpg")),
                                "albumMama": data_uri(os.path.join(ASSETS,"cg-album-mama.jpg")),
                                "kafeSemi": data_uri(os.path.join(ASSETS,"cg-kafe-semi.jpg")),
                                "hanabi": data_uri(os.path.join(ASSETS,"cg-hanabi.jpg")) if os.path.exists(os.path.join(ASSETS,"cg-hanabi.jpg")) else "",
                                "sambutApron": data_uri(os.path.join(ASSETS,"cg-sambut-apron.jpg")) if os.path.exists(os.path.join(ASSETS,"cg-sambut-apron.jpg")) else "",
                                "nasiPipi": data_uri(os.path.join(ASSETS,"cg-nasi-pipi.jpg")) if os.path.exists(os.path.join(ASSETS,"cg-nasi-pipi.jpg")) else "",
                                "yuiClose": data_uri(os.path.join(ASSETS,"cg-yui-close.jpg")) if os.path.exists(os.path.join(ASSETS,"cg-yui-close.jpg")) else "",
                                "sakit": data_uri(os.path.join(ASSETS,"cg-sakit.jpg")) if os.path.exists(os.path.join(ASSETS,"cg-sakit.jpg")) else "",
                                "sepayungPulang": data_uri(os.path.join(ASSETS,"cg-sepayung-pulang.jpg")) if os.path.exists(os.path.join(ASSETS,"cg-sepayung-pulang.jpg")) else "",
                                "kencanGerbang": data_uri(os.path.join(ASSETS,"cg-kencan-gerbang.jpg")) if os.path.exists(os.path.join(ASSETS,"cg-kencan-gerbang.jpg")) else "",
                                "jealousy": data_uri(os.path.join(ASSETS,"cg-jealousy.jpg")) if os.path.exists(os.path.join(ASSETS,"cg-jealousy.jpg")) else "",
                                "pagiMiso": data_uri(os.path.join(ASSETS,"cg-pagi-miso.jpg")) if os.path.exists(os.path.join(ASSETS,"cg-pagi-miso.jpg")) else "",
                                "belanjaBayi": data_uri(os.path.join(ASSETS,"cg-belanja-bayi.jpg")) if os.path.exists(os.path.join(ASSETS,"cg-belanja-bayi.jpg")) else "",
                                "mamaSakit": data_uri(os.path.join(ASSETS,"cg-mama-sakit.jpg")) if os.path.exists(os.path.join(ASSETS,"cg-mama-sakit.jpg")) else "",
                                "sandalMama": data_uri(os.path.join(ASSETS,"cg-sandal-mama.jpg")) if os.path.exists(os.path.join(ASSETS,"cg-sandal-mama.jpg")) else "",
                                "epilogMama": data_uri(os.path.join(ASSETS,"cg-epilog-mama.jpg")) if os.path.exists(os.path.join(ASSETS,"cg-epilog-mama.jpg")) else "",
                                "badTas": data_uri(os.path.join(ASSETS,"cg-bad-tas.jpg")) if os.path.exists(os.path.join(ASSETS,"cg-bad-tas.jpg")) else "",
                                "badMintaMaaf": data_uri(os.path.join(ASSETS,"cg-bad-minta-maaf.jpg")) if os.path.exists(os.path.join(ASSETS,"cg-bad-minta-maaf.jpg")) else "",
                                "mamaPuding": data_uri(os.path.join(ASSETS,"cg-mama-puding.jpg")),
                                "mamaBelanja": data_uri(os.path.join(ASSETS,"cg-mama-belanja.jpg")),
                                "mamaSoba": data_uri(os.path.join(ASSETS,"cg-mama-soba.jpg")),
                                "mamaPulih": data_uri(os.path.join(ASSETS,"cg-mama-pulih.jpg")),
                                "mamaTraktir": data_uri(os.path.join(ASSETS,"cg-mama-traktir.jpg")),
                                "mamaMutasi": data_uri(os.path.join(ASSETS,"cg-mama-mutasi.jpg"))},
                        "bgs": {"kafeHujan": data_uri(os.path.join(ASSETS,"bg-01-kafe-hujan.jpg")),
                                "kafeCerah": data_uri(os.path.join(ASSETS,"bg-02-kafe-cerah.jpg")),
                                "jalanStasiun": data_uri(os.path.join(ASSETS,"bg-03-jalan-stasiun.jpg")),
                                "ruangMakan": data_uri(os.path.join(ASSETS,"bg-04-ruang-makan.jpg")),
                                "dapur": data_uri(os.path.join(ASSETS,"bg-05-dapur.jpg")),
                                "ruangSantai": data_uri(os.path.join(ASSETS,"bg-06-ruang-santai.jpg")),
                                "deptStore": data_uri(os.path.join(ASSETS,"bg-08-dept-store.jpg")),
                                "pantaiBg": data_uri(os.path.join(ASSETS,"bg-09-pantai.jpg")),
                                "festivalBg": data_uri(os.path.join(ASSETS,"bg-10-festival.jpg")),
                                "kamar": data_uri(os.path.join(ASSETS,"bg-11-kamar.jpg")),
                                "akuariumBg": data_uri(os.path.join(ASSETS,"bg-12-akuarium.jpg")),
                                "kapel": data_uri(os.path.join(ASSETS,"bg-13-kapel.jpg")),
                                "kafeLuar": data_uri(os.path.join(ASSETS,"bg-14-kafe-luar.jpg")),
                                "stasiunSiang": data_uri(os.path.join(ASSETS,"bg-15-stasiun-siang.jpg")) if os.path.exists(os.path.join(ASSETS,"bg-15-stasiun-siang.jpg")) else "",
                                "stasiunHujan": data_uri(os.path.join(ASSETS,"bg-16-stasiun-hujan.jpg")) if os.path.exists(os.path.join(ASSETS,"bg-16-stasiun-hujan.jpg")) else "",
                                "stasiunSenja": data_uri(os.path.join(ASSETS,"bg-17-stasiun-senja.jpg")) if os.path.exists(os.path.join(ASSETS,"bg-17-stasiun-senja.jpg")) else "",
                                "dapurSore": data_uri(os.path.join(ASSETS,"bg-18-dapur-sore.jpg")) if os.path.exists(os.path.join(ASSETS,"bg-18-dapur-sore.jpg")) else "",
                                "ldkSiang": data_uri(os.path.join(ASSETS,"bg-19-ldk-siang.jpg")) if os.path.exists(os.path.join(ASSETS,"bg-19-ldk-siang.jpg")) else "",
                                "jalanKering": data_uri(os.path.join(ASSETS,"bg-21-jalan-kering.jpg")) if os.path.exists(os.path.join(ASSETS,"bg-21-jalan-kering.jpg")) else "",
                                "jalanHujanDeras": data_uri(os.path.join(ASSETS,"bg-22-jalan-hujan-deras.jpg")) if os.path.exists(os.path.join(ASSETS,"bg-22-jalan-hujan-deras.jpg")) else ""},
                        "ambs": {"hujan": audio_uri("rain-loop.mp3"),
                                 "kereta": audio_uri(os.path.join("ambience","kereta-tokyo.mp3")),
                                 "rumahJam": audio_uri(os.path.join("ambience","rumah-jam.mp3")),
                                 "dapur": audio_uri(os.path.join("ambience","dapur.mp3")),
                                 "jangkrik": audio_uri(os.path.join("ambience","malam-jangkrik.mp3")),
                                 "deptStoreAmb": audio_uri(os.path.join("ambience","dept-store.mp3")),
                                 "kafeRamai": audio_uri(os.path.join("ambience","kafe-ramai.mp3")),
                                 "hanabi": audio_uri(os.path.join("ambience","hanabi.mp3")),
                                 "ombak": audio_uri(os.path.join("ambience","ombak.mp3")),
                                 "akuarium": audio_uri(os.path.join("ambience","akuarium.mp3"))},
                        "bgms": {"rainy": audio_uri("bgm-rainy-cafe.mp3"),
                                 "cerah": audio_uri("bgm-cerah.mp3"),
                                 "pengakuan": audio_uri("bgm-pengakuan.mp3"),
                                 "dirawat": audio_uri("bgm-dirawat.mp3"),
                                 "apartemen": audio_uri("bgm-apartemen.mp3"),
                                 "epilog": audio_uri("bgm-epilog.mp3"),
                                 "badend": audio_uri("bgm-badend.mp3"),
                                 "pantai": audio_uri("bgm-pantai.mp3"),
                                 "akuarium": audio_uri("bgm-akuarium.mp3"),
                                 "ciuman": audio_uri("bgm-ciuman.mp3"),
                                 "lamaran": audio_uri("bgm-lamaran.mp3"),
                                 "piano": audio_uri("bgm-piano.mp3")},
                        "voices": {f[:-4]: audio_uri(os.path.join("voices", f))
                                   for f in sorted(os.listdir(os.path.join(ASSETS, "audio", "voices")))
                                   if f.endswith(".mp3") and f!="mou-full-backup.mp3"}
                        if os.path.isdir(os.path.join(ASSETS, "audio", "voices")) else {}})

HTML = r"""<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no">
<title>雨宿りの隣 — VN Gahamama Demo Chapter 1</title>
<style>
  /*__FONTS__*/
  *{box-sizing:border-box;margin:0;padding:0;-webkit-tap-highlight-color:transparent}
  html,body{height:100%;background:#14100e;font-family:"Zen Maru Gothic","Hiragino Maru Gothic ProN","Noto Sans JP",sans-serif;color:#fff;overflow:hidden}
  #stage{position:relative;width:100vw;height:100dvh;overflow:hidden;background:#000}
  .layer{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:opacity .9s ease}
  #bgImg{z-index:1}#cgImg{z-index:2;opacity:0;pointer-events:none}
  #cgImg.show{opacity:1;animation:cgzoom 14s ease-out forwards}
  body:not(.playing) #cgImg.show{animation:titlebreath 6.5s ease-in-out infinite alternate}
  @keyframes titlebreath{from{transform:scale(1.045) translate(0,0)}to{transform:scale(1.075) translate(-.7%,-.9%)}}
  #rainFx{position:absolute;inset:-12% 0;z-index:3;pointer-events:none;opacity:.16;
    background:repeating-linear-gradient(102deg,transparent 0 46px,rgba(210,230,255,.85) 46px 47px,transparent 47px 96px);
    background-size:220px 340px;animation:rainfall .55s linear infinite}
  @keyframes rainfall{from{background-position:0 -340px}to{background-position:-70px 0}}
  body.playing #rainFx{display:none}
  /* efek layar per adegan */
  #fxOverlay{position:absolute;inset:0;z-index:6;pointer-events:none;opacity:0}
  .fx-shake{animation:fxshake .45s ease}
  @keyframes fxshake{0%,100%{transform:translate(0,0)}15%{transform:translate(-9px,3px)}
    35%{transform:translate(8px,-3px)}55%{transform:translate(-6px,-2px)}75%{transform:translate(5px,2px)}}
  .fx-shake-soft{animation:fxshakesoft .4s ease}
  @keyframes fxshakesoft{0%,100%{transform:translate(0,0)}30%{transform:translate(-4px,1px)}65%{transform:translate(4px,-1px)}}
  #fxOverlay.flash{background:#fff;animation:fxflash .5s ease}
  @keyframes fxflash{0%{opacity:0}18%{opacity:.85}100%{opacity:0}}
  #fxOverlay.heartbeat{background:radial-gradient(ellipse at center,transparent 52%,rgba(190,40,70,.5) 100%);
    animation:fxheart 1.15s ease-in-out 2}
  @keyframes fxheart{0%,100%{opacity:0}22%{opacity:1}42%{opacity:.25}62%{opacity:.9}}
  #fxOverlay.warm{background:radial-gradient(ellipse at 68% 42%,rgba(255,176,120,.34),transparent 62%);
    animation:fxwarm 1.8s ease}
  @keyframes fxwarm{0%{opacity:0}30%{opacity:1}100%{opacity:0}}
  #fxOverlay.cold{background:linear-gradient(rgba(38,52,84,.34),rgba(20,28,48,.5));
    animation:fxcold 2.4s ease}
  @keyframes fxcold{0%{opacity:0}25%{opacity:1}100%{opacity:0}}
  #fxOverlay.sparkle{background:
    radial-gradient(circle at 62% 30%,rgba(255,230,170,.9) 0 2px,transparent 3px),
    radial-gradient(circle at 74% 22%,rgba(255,200,220,.9) 0 2px,transparent 3px),
    radial-gradient(circle at 82% 38%,rgba(255,240,200,.9) 0 2px,transparent 3px),
    radial-gradient(circle at 68% 48%,rgba(255,210,230,.8) 0 2px,transparent 3px);
    animation:fxspark 1.3s ease}
  @keyframes fxspark{0%{opacity:0;transform:translateY(8px)}35%{opacity:1}100%{opacity:0;transform:translateY(-14px)}}
  @keyframes cgzoom{from{transform:scale(1.07)}to{transform:scale(1)}}
  #fade{position:absolute;inset:0;z-index:6;background:#000;opacity:0;pointer-events:none;transition:opacity .7s ease}
  #fade.on{opacity:1}
  #shade{position:absolute;inset:0;z-index:3;background:linear-gradient(to top,rgba(10,6,4,.55),transparent 45%);pointer-events:none}
  /* sprite bergerak ala Live2D ringan */
  #spriteWrap{position:absolute;z-index:4;right:6%;bottom:-2dvh;height:min(94dvh,150vw);aspect-ratio:0.72;pointer-events:none;
    animation:breathe 3.6s ease-in-out infinite;transform-origin:50% 100%}
  #spriteSway{position:absolute;inset:0;animation:sway 5.2s ease-in-out infinite;transform-origin:50% 100%;transition:transform .6s ease}
  #spriteSway.tiltL{transform:rotate(-1.4deg)} #spriteSway.tiltR{transform:rotate(1.1deg)}
  .sprite{position:absolute;inset:0;width:100%;height:100%;object-fit:contain;object-position:bottom center;
    transition:opacity .45s ease;filter:drop-shadow(0 10px 24px rgba(0,0,0,.45))}
  #spriteWrap.talking{animation-duration:1.1s}
  @keyframes breathe{0%,100%{transform:translateY(0) scale(1)}50%{transform:translateY(-6px) scale(1.006)}}
  @keyframes sway{0%,100%{transform:rotate(-.35deg)}50%{transform:rotate(.35deg)}}
  #spriteWrap.hidden{opacity:0;transition:opacity .6s}
  #spriteWrap.edge-right{right:-2%}
  /* meter */
  #meters{position:absolute;z-index:8;top:12px;left:16px;display:flex;gap:22px}
  .meter{display:flex;flex-direction:column;align-items:center;gap:1px;position:relative;
    filter:drop-shadow(0 3px 8px rgba(0,0,0,.55))}
  .meter .icon{position:relative;width:54px;height:54px}
  .meter .icon svg{position:absolute;inset:0;width:100%;height:100%}
  .meter .icon .base{color:rgba(255,244,238,.28)}
  .meter .icon rect{transition:y .8s cubic-bezier(.2,.9,.3,1.15),height .8s cubic-bezier(.2,.9,.3,1.15)}
  .meter .icon .fillwrap svg{position:absolute;left:0;bottom:0;width:54px;height:54px}
  #meterLove .fillwrap{color:#ff5d7e} #meterTrust .fillwrap{color:#2fbfa5}
  .meter .mlabel{font-size:14px;margin-top:2px;font-weight:700;letter-spacing:.18em;text-shadow:0 1px 6px rgba(0,0,0,.8);line-height:1.15}
  .meter .msub{font-size:8.5px;letter-spacing:.16em;color:#ffd9c4;text-transform:uppercase;text-shadow:0 1px 5px rgba(0,0,0,.8)}
  .meter.pulse{animation:pulse .55s ease} @keyframes pulse{40%{transform:scale(1.18)}}
  .floatup{position:absolute;left:50%;top:-6px;transform:translateX(-50%);font-size:15px;font-weight:800;
    pointer-events:none;animation:floatup 1.1s ease-out forwards;text-shadow:0 2px 8px rgba(0,0,0,.7)}
  @keyframes floatup{to{transform:translateX(-50%) translateY(-30px);opacity:0}}
  /* tombol atas */
  #tools{position:absolute;z-index:9;pointer-events:auto;top:14px;right:14px;display:flex;gap:8px;flex-wrap:wrap;justify-content:flex-end;max-width:62vw}
  .tbtn.on{background:rgba(217,106,82,.85);border-color:rgba(255,255,255,.35)}
  .tbtn{background:rgba(18,11,8,.55);backdrop-filter:blur(6px);border:1px solid rgba(255,255,255,.22);color:#fff;
    border-radius:3px;padding:6px 11px;font-size:13px;cursor:pointer;font-family:inherit;letter-spacing:.05em}
  .tbtn:active{transform:scale(.95)} .tbtn.off{opacity:.45}
  /* kotak dialog */
  #dialog{position:absolute;z-index:7;left:50%;transform:translateX(-50%);bottom:max(16px,env(safe-area-inset-bottom));
    width:min(940px,95vw);background:rgba(24,15,11,.78);backdrop-filter:blur(10px);
    border:1px solid rgba(255,214,190,.28);border-radius:6px;padding:24px 26px 16px;cursor:pointer;min-height:132px;
    box-shadow:0 18px 50px rgba(0,0,0,.5)}
  #name{position:absolute;top:-15px;left:20px;background:#c65a41;color:#fff;
    font-weight:700;font-size:16px;padding:4px 18px;border-radius:3px;letter-spacing:.12em;box-shadow:0 4px 14px rgba(0,0,0,.35)}
  #name:empty{display:none}
  #name rt{font-size:.52em;color:#ffe3d3;font-weight:500}
  #name .romaji{font-size:.72em;letter-spacing:.06em;opacity:.85;font-weight:500}
  #jp{font-family:"M PLUS Rounded 1c","Hiragino Maru Gothic ProN",sans-serif;font-size:clamp(18px,2.35vw,23px);line-height:1.68;font-weight:500;letter-spacing:.035em;text-shadow:0 1px 3px rgba(0,0,0,.6)}
  #id{margin-top:5px;font-size:clamp(12.5px,1.65vw,15px);line-height:1.55;color:#ffd9c4;opacity:.95}
  #id.hidden{display:none}
  #jp ruby{ruby-position:over}
  #jp rt{font-size:.42em;color:#ffcfb8;letter-spacing:.08em;font-weight:500}
  #dialog.narration #jp{font-family:"Kiwi Maru",serif;font-style:italic;font-weight:500;letter-spacing:.01em;
    color:#e8ddd2;letter-spacing:.05em}
  #dialog.narration #id{font-style:italic;color:#d8c8b8}
  #next{position:absolute;right:18px;bottom:10px;font-size:14px;color:#ffb59d;animation:bob 1.1s ease-in-out infinite}
  @keyframes bob{50%{transform:translateY(4px)}}
  /* pilihan */
  #choices{position:absolute;z-index:15;pointer-events:none;touch-action:manipulation;inset:0;display:none;flex-direction:column;align-items:center;justify-content:center;
    gap:14px;background:rgba(12,7,5,.38);padding:20px}
  #choices.show{display:flex}
  .choice{pointer-events:auto;touch-action:manipulation;width:min(640px,92vw);background:rgba(22,13,9,.88);border:1px solid rgba(255,255,255,.16);
    border-left:3px solid rgba(255,181,157,.35);color:#fff;font-family:inherit;
    border-radius:3px;padding:14px 22px;cursor:pointer;text-align:left;transition:transform .15s,border-color .15s,background .15s}
  .choice:hover,.choice:active{transform:translateX(6px);border-left-color:#ff9d7e;background:rgba(52,28,19,.94)}
  .choice .cjp{font-size:clamp(17px,2.4vw,21px);font-weight:700;line-height:1.5}
  .choice .cid{margin-top:4px;font-size:14px;color:#ffd9c4}
  /* layar judul / akhir */
  #endCard{display:flex;flex-direction:column;align-items:center;text-align:center;max-width:min(760px,92vw)}
  #endScreen.bad{background:rgba(8,10,14,.72);backdrop-filter:grayscale(.7) brightness(.75)}
  #endScreen.bad #endTitle{position:relative;color:#dbe7f2;text-shadow:0 0 18px rgba(150,190,230,.55),0 2px 8px #000;animation:badFlicker 2.8s ease-in-out infinite}
  #endHint.hidden{display:none!important}#endHint{position:relative;z-index:5;pointer-events:auto;touch-action:manipulation;margin-top:20px;cursor:pointer;max-width:620px;text-align:center;align-self:center;line-height:1.55;font-size:13px}
  #endHint summary{pointer-events:auto;touch-action:manipulation;list-style:none;color:#fff;display:inline-block;border:1px solid rgba(255,214,190,.45);border-radius:3px;padding:7px 22px;background:rgba(20,12,8,.55);transition:border-color .15s,background .15s}
  #endHint summary::-webkit-details-marker{display:none}
  #endHint summary:hover{border-color:#ffb59d;background:rgba(52,28,19,.85)}
  #endHint .hj{font-size:19px;font-weight:700;letter-spacing:.12em}
  #endHint .hi{display:block;font-size:10px;letter-spacing:.22em;color:#ffb59d;margin-top:1px}
  #endHintBody{margin-top:8px;color:#ffe9dc;text-align:center}
  #endScreen.bad #endSub{color:#fff;background:rgba(120,28,24,.88);border:1px solid rgba(255,150,140,.55);border-radius:4px;padding:8px 14px;letter-spacing:.04em;display:inline-block;font-weight:700;box-shadow:0 10px 28px rgba(0,0,0,.45)}
  @keyframes badFlicker{0%,100%{opacity:1}48%{opacity:.82}52%{opacity:.96}74%{opacity:.88}}
  .screen{position:absolute;z-index:10;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;
    text-align:center;padding:24px;background:linear-gradient(to top,rgba(16,9,6,.88),rgba(16,9,6,.25) 55%,transparent)}
  .screen.hidden{display:none}
  #titleScreen{align-items:flex-start;justify-content:center;text-align:left;padding-left:7vw;
    background:linear-gradient(to right,rgba(255,190,160,.34),rgba(255,205,175,.14) 46%,transparent 72%),
               linear-gradient(to top,rgba(255,190,160,.30),transparent 42%)}
  /* title menu + eyecatch: JP dan ID selalu tampil bareng gaya lama */
  #titleScreen .mjp,#titleScreen .mid,#eyeJp,#eyeId{display:block!important}
  body.lang-id #titleScreen .menubtn .mid{font-size:12px;font-weight:700;letter-spacing:.22em;text-transform:uppercase}
  body.lang-id #eyeId{font-size:13px;font-weight:700;letter-spacing:.32em}
  #titleScreen .logo{font-family:"Shippori Mincho","Hiragino Mincho ProN","Yu Mincho",serif;font-weight:700;
    letter-spacing:.1em;text-shadow:0 3px 26px rgba(0,0,0,.9),0 0 60px rgba(232,131,107,.35)}
  #musicHint{font-size:12.5px;letter-spacing:.14em;color:#ffd9c4;opacity:.85;margin:-18px 0 26px 4px;
    text-shadow:0 2px 10px rgba(0,0,0,.8);animation:bob 1.6s ease-in-out infinite}
  .logosub{font-size:12px;letter-spacing:.34em;color:#ffd9c4;text-transform:uppercase;
    margin:-4px 0 32px 4px;text-shadow:0 2px 10px rgba(0,0,0,.8)}
  .menurow{display:flex;flex-direction:column;gap:4px;align-items:stretch;margin-top:34px;min-width:min(300px,72vw)}
  /* save slots dengan thumbnail */
  #slots{position:absolute;z-index:11;inset:0;display:none;background:rgba(14,9,7,.97);padding:14px 18px 12px;overflow:hidden;flex-direction:column}
  #slots.show{display:flex}
  #slots h2{text-align:center;font-size:22px;letter-spacing:.08em;margin-bottom:6px}
  #slots .hint{text-align:center;color:#ffd9c4;font-size:13.5px;margin-bottom:10px}
  #slotGrid{display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:repeat(2,minmax(0,1fr));gap:12px;max-width:1080px;margin:0 auto;width:100%;flex:1;min-height:0}
  .slot{position:relative;border:1.5px solid rgba(255,190,160,.35);border-radius:16px;overflow:hidden;cursor:pointer;
    background:#241610;transition:transform .15s,border-color .15s;text-align:left;color:#fff;padding:0;
    display:flex;flex-direction:column;min-height:0;font-family:inherit}
  .slot:hover{transform:translateY(-3px);border-color:#ffb59d}
  .slot .thumb{position:relative;flex:1 1 auto;min-height:0;background:#3a2a20;overflow:hidden}
  .slot .thumb img.bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
  .slot .thumb img.sp{position:absolute;right:4%;bottom:0;height:96%;object-fit:contain}
  .slot .thumb .empty{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;color:rgba(255,255,255,.45);font-size:15px}
  .slot .meta{padding:8px 12px 9px}
  .slot .meta .no{font-weight:800;color:#ffb59d;font-size:13px;letter-spacing:.06em;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
  .slot .meta .prev{font-size:14.5px;line-height:1.5;margin-top:3px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
  .slot .meta .sub2{font-size:12px;color:rgba(255,217,196,.8);margin-top:4px}
  #slotPager,#galPager{display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:8px;margin-top:10px;flex:none}
  #slotPager button,#galPager button{font-family:inherit;color:#fff;background:rgba(20,12,8,.6);border:1px solid rgba(255,214,190,.35);
    border-radius:3px;padding:7px 14px;font-size:14px;font-weight:700;cursor:pointer;min-width:42px}
  #slotPager button:hover:not(:disabled),#slotPager button:active:not(:disabled),#galPager button:hover:not(:disabled),#galPager button:active:not(:disabled){background:rgba(255,157,126,.18);border-color:#ffb59d}
  #slotPager button:disabled,#galPager button:disabled{opacity:.32;cursor:default}
  #slotPager button.on,#galPager button.on{background:#8a4a3a;border-color:#ffb59d}
  #slotPageNums,#galPageNums{display:flex;flex-wrap:wrap;justify-content:center;gap:6px;max-width:100%}
  #slotPageLabel,#galPageLabel{color:#ffd9c4;font-size:12.5px;letter-spacing:.08em;margin:0 4px;white-space:nowrap}
  .screen h1{font-size:clamp(38px,8vw,72px);letter-spacing:.14em;text-shadow:0 4px 30px rgba(0,0,0,.8);font-weight:800}
  .screen .sub{margin-top:8px;font-size:clamp(15px,2.4vw,20px);color:#ffd9c4}
  .screen .chap{margin-top:26px;font-size:clamp(16px,2.6vw,22px);font-weight:700}
  .screen .chapid{margin-top:4px;color:#ffd9c4;font-size:15px}
  .menubtn{background:transparent;border:none;border-bottom:1px solid rgba(255,255,255,.18);color:#fff;
    font-family:inherit;text-align:left;padding:10px 14px 9px;cursor:pointer;transition:background .18s,transform .18s,border-color .18s}
  .menubtn .mjp{display:block;font-size:27px;font-weight:700;letter-spacing:.22em;line-height:1.25;
    text-shadow:0 2px 14px rgba(0,0,0,.75)}
  .menubtn .mid{display:block;font-size:12px;letter-spacing:.14em;color:#ffd9c4;margin-top:2px;text-transform:uppercase}
  .menubtn:hover,.menubtn:active{background:rgba(255,157,126,.14);transform:translateX(8px);border-bottom-color:#ff9d7e}
  .bigbtn{margin-top:30px;background:rgba(198,90,65,.92);border:1px solid rgba(255,255,255,.3);color:#fff;
    font-family:inherit;font-size:17px;font-weight:700;padding:13px 40px;border-radius:3px;cursor:pointer;letter-spacing:.08em}
  .bigbtn:active{transform:scale(.97)}
  .ghostbtn{margin-top:12px;background:rgba(18,11,8,.55);border:1px solid rgba(255,255,255,.35);color:#fff;
    font-family:inherit;font-size:15px;padding:10px 30px;border-radius:3px;cursor:pointer}
  .note{margin-top:26px;font-size:12.5px;color:rgba(255,255,255,.65);max-width:430px;line-height:1.7}
  /* backlog */
  #settings{position:absolute;z-index:12;inset:0;display:none;background:rgba(14,9,7,.94);
    padding:44px 20px;overflow-y:auto}
  #settings h2{font-family:"Shippori Mincho",serif;font-size:30px;letter-spacing:.24em;text-align:center;margin:0 0 6px}
  #settings .ssub{text-align:center;font-size:10px;letter-spacing:.3em;color:#ffb59d;text-transform:uppercase;margin-bottom:30px}
  .srow{max-width:560px;margin:0 auto 22px;display:flex;align-items:center;gap:16px}
  .srow .slab{width:190px;flex:none}
  .srow .sjp{font-size:17px;font-weight:700;letter-spacing:.08em}
  .srow .sid{font-size:9.5px;letter-spacing:.18em;color:#ffb59d;text-transform:uppercase;margin-top:2px}
  .srow input[type=range]{flex:1;accent-color:#ff8fab;height:28px;cursor:pointer}
  .srow .sval{width:44px;text-align:right;font-size:13px;color:#ffd9c4}
  .stoggle{flex:1;display:flex;gap:8px}
  .stoggle button{flex:1;padding:9px;border:1px solid rgba(255,255,255,.28);background:rgba(20,12,8,.6);
    color:#fff7f0;border-radius:3px;font:inherit;font-weight:700;cursor:pointer}
  .stoggle button.on{background:#8a4a3a;border-color:#ffb59d}
  #backlog{position:absolute;z-index:25;inset:0;display:none;background:rgba(14,9,7,.97);padding:64px 28px 28px;overflow-y:auto}
  #backlog.show{display:block}
  #backlog .row{max-width:820px;margin:0 auto 18px;padding:4px 0 14px 20px;border-left:3px solid rgba(255,157,126,.75);border-bottom:1px solid rgba(255,214,190,.14)}
  #backlog .bn{color:#ffb59d;font-weight:700;font-size:14px;letter-spacing:.08em;margin-bottom:4px}
  #backlog .bj{font-size:18px;line-height:1.65;margin-top:2px;color:#fff}
  #backlog .bi{font-size:14px;line-height:1.55;color:#ffd9c4;margin-top:5px}
  #music{position:absolute;inset:0;z-index:38;background:rgba(14,10,8,.97);padding:26px;overflow:auto}
  #gallery{position:absolute;inset:0;z-index:38;background:rgba(14,10,8,.97);padding:18px 22px 14px;
    overflow:hidden;display:flex;flex-direction:column}
  #gallery.hidden,#galView.hidden,#music.hidden{display:none}
  #musicList{max-width:640px;margin:0 auto;display:flex;flex-direction:column;gap:8px}
  .musItem{display:flex;align-items:center;gap:14px;width:100%;text-align:left;color:#fff;font-family:inherit;
    background:rgba(255,255,255,.04);border:1px solid rgba(255,214,190,.22);border-left:3px solid rgba(255,181,157,.3);
    border-radius:3px;padding:11px 16px;cursor:pointer;transition:transform .15s,border-color .15s,background .15s}
  .musItem:hover,.musItem:active{transform:translateX(6px);border-left-color:#ff9d7e;background:rgba(52,28,19,.9)}
  .musItem.playing{border-left-color:#ff5d7e;background:rgba(80,34,28,.9)}
  .musItem .mplay{font-size:16px;color:#ffb59a;width:22px;text-align:center;flex:none}
  .musItem .mjp2{font-size:17px;font-weight:700;letter-spacing:.06em}
  .musItem .mid2{font-size:11px;letter-spacing:.14em;color:#ffb59a;text-transform:uppercase;margin-top:1px}
  .savebtns{display:flex;gap:10px;flex:1}
  .savebtns button{flex:1;padding:9px;border:1px solid rgba(255,255,255,.28);background:rgba(20,12,8,.6);
    color:#fff7f0;border-radius:3px;font:inherit;font-weight:700;cursor:pointer}
  .savebtns button:active{transform:scale(.97)}
  .galHead{display:flex;justify-content:space-between;align-items:flex-start;margin-bottom:14px;flex:none}
  .galJp{font-family:"Shippori Mincho",serif;font-size:32px;letter-spacing:.16em}
  .galId{font-size:11px;letter-spacing:.3em;text-transform:uppercase;color:#ffb59a;margin-top:4px}
  #btnGalClose{background:none;border:1px solid rgba(255,214,190,.4);color:#fff;padding:8px 16px;border-radius:3px;cursor:pointer}
  #galFilters{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin-bottom:12px;flex:none}
  #galFilters button{font-family:inherit;color:#fff;background:rgba(20,12,8,.6);
    border:1px solid rgba(255,214,190,.35);border-radius:999px;padding:7px 16px;
    font-size:14px;font-weight:700;cursor:pointer}
  #galFilters button:hover,#galFilters button:active{background:rgba(255,157,126,.18);border-color:#ffb59d}
  #galFilters button.on{background:#8a4a3a;border-color:#ffb59d}
  #galFilters button.on[data-route="romance"]{background:#8a2f45;border-color:#ff8fab}
  #galFilters button.on[data-route="mama"]{background:#1f5a4d;border-color:#5fe3c8}
  #galFilters button.on[data-route="bad"]{background:#33415c;border-color:#9db8dd}
  #galFilters .galFCount{opacity:.75;font-weight:400;font-size:12px;margin-left:4px}
  #galGrid{display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:repeat(2,minmax(0,1fr));
    gap:12px;max-width:1080px;margin:0 auto;width:100%;flex:1;min-height:0}
  .galItem{border:1px solid rgba(255,214,190,.25);border-radius:6px;overflow:hidden;cursor:pointer;
    background:#201612;display:flex;flex-direction:column;min-height:0}
  .galItem.locked{cursor:default}
  .galItem img{width:100%;flex:1 1 auto;min-height:0;object-fit:contain;object-position:center;background:#17100c;display:block}
  .galItem.locked img{filter:brightness(.18) blur(3px)}
  .galLocked{flex:1 1 auto;min-height:0;display:flex;align-items:center;justify-content:center;font-size:44px;color:rgba(255,214,190,.35);background:linear-gradient(160deg,#2a1d16,#17100c)}
  .galCap{padding:7px 10px 8px;font-size:13px;line-height:1.35;flex:none;white-space:normal;overflow:visible;overflow-wrap:break-word}
  .galCap small{display:block;color:#ffb59a;font-size:10.5px;line-height:1.3;letter-spacing:.08em;text-transform:uppercase;margin-top:2px;white-space:normal;overflow-wrap:break-word}
  #galView{position:fixed;inset:0;background:rgba(0,0,0,.94);z-index:39;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;cursor:pointer}
  #galImg{max-width:96vw;max-height:86dvh;object-fit:contain}
  #galCap{font-size:15px;color:#ffd9c4}
  #nameModal{position:absolute;inset:0;z-index:40;background:rgba(10,8,7,.78);display:flex;align-items:center;justify-content:center}
  #nameModal.hidden{display:none}
  .nameCard{position:relative;max-height:92dvh;overflow-y:auto;background:linear-gradient(160deg,rgba(58,40,32,.98),rgba(38,27,22,.98));
    border:1px solid rgba(255,181,154,.45);border-top:3px solid #c65a41;border-radius:10px;
    padding:30px 32px 26px;width:min(400px,92vw);box-shadow:0 24px 70px rgba(0,0,0,.65);text-align:center}
  .nameJp{font-family:"Shippori Mincho",serif;font-size:26px;letter-spacing:.1em}
  .nameId{font-size:12px;letter-spacing:.24em;text-transform:uppercase;color:#ffb59a;margin:4px 0 20px}
  .nameCard label{display:block;font-size:13px;color:#ffd9c4;margin-bottom:14px}
  .nameCard input{display:block;width:100%;margin-top:6px;padding:10px 12px;font-size:17px;color:#fff;text-align:center;
    background:rgba(255,255,255,.07);border:1px solid rgba(255,214,190,.35);border-radius:4px;outline:none}
  .nameCard input:focus{border-color:#ffb59a}
  .nameHint{font-size:12px;line-height:1.5;color:#cbb8ac;margin-bottom:18px}
  #btnNameOk{display:block;width:100%;text-align:center;background:none;border:none;border-bottom:1px solid rgba(255,214,190,.35);
    padding:8px 2px 10px;cursor:pointer;color:#fff;transition:padding-left .25s;font:inherit;font-size:22px;font-weight:700;letter-spacing:.08em}
  #btnNameOk:hover{padding-left:10px}
  #btnNameOk .mjp{display:block;font-size:24px;font-weight:700;letter-spacing:.14em}
  #btnNameOk .mid{display:block;font-size:10.5px;letter-spacing:.34em;text-transform:uppercase;color:#ffb59a;margin-top:2px}
  #btnNameOk[aria-disabled="true"]{opacity:.38;cursor:not-allowed}
  #btnNameOk[aria-disabled="true"]:hover{padding-left:2px}
  .nameError{display:none;color:#ffb59a;font-size:12.5px;line-height:1.5;margin:-6px 0 12px}
  .nameError.show{display:block}
  #btnNameDefault{display:block;width:100%;text-align:center;background:none;border:none;
    padding:12px 2px 2px;cursor:pointer;color:#ffd9c4;font:inherit;font-size:15px;font-weight:700;letter-spacing:.06em}
  #btnNameDefault .mjp{display:block;font-size:16px;font-weight:700;letter-spacing:.1em}
  #btnNameDefault .mid{display:block;font-size:10px;letter-spacing:.28em;text-transform:uppercase;color:#ffb59a;margin-top:2px}
  #btnNameClose{position:absolute;top:6px;right:6px;width:44px;height:44px;background:none;border:none;
    color:#ffd9c4;font-size:22px;line-height:1;cursor:pointer;border-radius:6px}
  #btnNameClose:active{background:rgba(255,255,255,.08)}
  #eyecatch{position:absolute;inset:0;z-index:30;background:rgba(10,8,7,1);display:flex;flex-direction:column;
    align-items:center;justify-content:center;gap:14px;opacity:0;pointer-events:none;transition:opacity .45s}
  #eyecatch.show{opacity:1;pointer-events:auto;transition:none}
  #eyeJp{font-family:"Shippori Mincho",serif;font-size:clamp(30px,6vw,54px);letter-spacing:.18em;color:#fff}
  #eyeJp ruby{ruby-position:over}
  #eyeJp rt{font-size:.3em;letter-spacing:.12em;color:#ffb59a;font-weight:500}
  #backlog .bj ruby,#choices .cjp ruby,.galCap ruby,#galCap ruby{ruby-position:over}
  #backlog .bj rt{font-size:.45em;color:#ffcfb8;letter-spacing:.06em}
  #choices .cjp rt,.galCap rt,#galCap rt{font-size:.45em;color:#ffcfb8;letter-spacing:.05em}
  #eyeId{font-size:13px;letter-spacing:.32em;text-transform:uppercase;color:#ffb59a}
  #toast{position:absolute;z-index:60;left:50%;top:70px;transform:translateX(-50%) translateY(-8px);background:rgba(30,18,13,.92);
    border:1px solid rgba(255,190,160,.5);padding:9px 20px;border-radius:999px;font-size:14px;opacity:0;transition:.35s;pointer-events:none}
  #toast.show{opacity:1;transform:translateX(-50%)}
  body:not(.playing) #meters,body:not(.playing) #tools,body:not(.playing) #dialog,body:not(.playing) #spriteWrap{opacity:0;pointer-events:none}
  body.ended #meters,body.ended #tools,body.ended #dialog,body.ended #spriteWrap{opacity:0!important;pointer-events:none!important}
  #meters,#tools,#dialog{transition:opacity .5s ease}
  @media (max-width:640px){#spriteWrap{right:50%;transform:translateX(58%);height:92dvh;bottom:-2dvh}
    @keyframes breathe{0%,100%{transform:translateX(58%) translateY(0)}50%{transform:translateX(58%) translateY(-6px)}}
    #dialog{min-height:142px;padding:17px 19px 14px;width:95vw}}
  /* mobile landscape: fit layar, dialog ringkas */
  @media (max-height:520px){
    #titleScreen{padding:10px 0 10px 6vw;justify-content:center}
    #titleScreen .logo{font-size:clamp(28px,8dvh,42px);margin:0;line-height:1.1}
    .logosub{font-size:9px;margin:2px 0 5px 3px}
    #musicHint{margin:0 0 5px 3px;font-size:10.5px}
    .menurow{margin-top:3px;gap:0;min-width:min(250px,44vw)}
    .menubtn{padding:3px 10px 3px}
    .menubtn .mjp{font-size:clamp(15px,4.1dvh,19px)}
    .menubtn .mid{font-size:9px;margin-top:0}
    .note{display:none}
    #dialog{width:min(860px,96vw);min-height:0;padding:16px 18px 10px;bottom:8px}
    #jp{font-size:clamp(15px,4.4dvh,19px);line-height:1.5}
    #id{font-size:clamp(11px,3.2dvh,13px);margin-top:3px;line-height:1.45}
    #name{font-size:13px;top:-24px;padding:3px 14px}
    #next{bottom:6px;right:12px;font-size:12px}
    #tools{top:8px;right:8px;gap:5px}
    .tbtn{padding:4px 8px;font-size:11.5px}
    #meters{top:8px;left:10px;gap:14px}
    .meter .icon{width:38px;height:38px}
    .meter .icon .fillwrap svg{width:38px;height:38px}
    .meter .mlabel{font-size:11px}
    .meter .msub{font-size:7px}
    #spriteWrap{height:96dvh}
    .choice{padding:9px 16px}
    .choice .cjp{font-size:16px}
    .choice .cid{font-size:12px}
    #choices{gap:9px;padding:12px}
    #slots{padding:8px 14px}
    #slots h2{font-size:17px;margin-bottom:2px}
    #slots .hint{font-size:11px;margin-bottom:4px}
    #slotGrid{gap:9px}
    .slot{border-radius:10px}
    .slot .thumb{min-height:0}
    #slotPager,#galPager{gap:6px;margin-top:6px}
    #slotPager button,#galPager button{padding:4px 10px;font-size:12px;min-width:34px}
    #slotPageLabel,#galPageLabel{font-size:11px}
    #gallery{padding:8px 14px}
    #galFilters{gap:6px;margin-bottom:6px}
    #galFilters button{padding:4px 11px;font-size:12px}
    .galHead{margin-bottom:6px}
    .galJp{font-size:20px}
    #galGrid{gap:9px}
    .galCap{padding:3px 8px 4px;font-size:11px;line-height:1.25;flex:none}
    .galCap small{display:none}.galJp{font-size:16px}.galId{display:none}
    .galItem{min-height:0}.galItem img{flex:1 1 auto;min-height:0;height:auto;object-fit:contain}
    .galLocked{flex:1 1 auto;min-height:0;font-size:28px}
    #galGrid{grid-template-rows:repeat(2,minmax(0,1fr))}
    .galCap small{font-size:10px}
    .slot .meta{padding:5px 10px 6px}
    .slot .meta .no{font-size:11px}
    .slot .meta .prev{font-size:12px}
    .slot .meta .sub2{font-size:10.5px;margin-top:1px}
    #btnSlotsClose{padding:6px 16px;font-size:13px;top:8px!important;right:10px!important}
    #settings{padding:16px 20px}
    #settings h2{font-size:22px}
    #settings .ssub{margin-bottom:14px}
    .srow{margin-bottom:12px}
    #music{padding:14px 18px}
    .musItem{padding:7px 14px}
  }

  /* ==== UI A: Krem Peach Sakura Rain (dipilih Bagas 2026-12-14) ==== */
  :root{--ui-ink:#5b3a2e;--ui-accent:#c65a41;--ui-accent2:#d96a4f;--ui-card:#fffaf3;--ui-line:rgba(198,90,65,.35)}
  #gallery,#music,#settings,#slots,#backlog{
    background:
      radial-gradient(circle at 12% 18%,rgba(255,183,197,.35) 0 7px,transparent 8px),
      radial-gradient(circle at 84% 12%,rgba(255,183,197,.3) 0 6px,transparent 7px),
      radial-gradient(circle at 68% 78%,rgba(255,183,197,.28) 0 8px,transparent 9px),
      radial-gradient(circle at 26% 86%,rgba(255,183,197,.3) 0 6px,transparent 7px),
      radial-gradient(circle at 46% 34%,rgba(255,205,190,.35) 0 5px,transparent 6px),
      radial-gradient(ellipse 60% 45% at 88% 100%,rgba(255,190,160,.55),transparent 70%),
      radial-gradient(ellipse 55% 40% at 4% 0%,rgba(255,220,200,.7),transparent 70%),
      linear-gradient(160deg,#fff6ea 0%,#ffe9d6 55%,#ffdcc4 100%);
    color:var(--ui-ink)}
  .galJp{color:var(--ui-ink)}
  .galId{color:var(--ui-accent)}
  #btnGalClose,#btnMusicClose{background:var(--ui-card);border:1.5px solid var(--ui-accent);color:var(--ui-ink);
    border-radius:999px;padding:9px 26px;font-family:inherit;font-weight:700;font-size:15px;cursor:pointer;
    box-shadow:0 4px 0 rgba(198,90,65,.25)}
  #galFilters button{color:var(--ui-ink);background:rgba(255,250,243,.92);border:1.5px solid rgba(198,90,65,.22);
    padding:8px 20px;box-shadow:0 3px 0 rgba(198,90,65,.14)}
  #galFilters button:hover,#galFilters button:active{background:#fff;border-color:var(--ui-accent)}
  #galFilters button.on,#galFilters button.on[data-route="romance"],
  #galFilters button.on[data-route="mama"],#galFilters button.on[data-route="bad"]{
    background:var(--ui-accent2);border-color:var(--ui-accent2);color:#fff;box-shadow:0 4px 0 rgba(160,64,40,.35)}
  .galItem{background:var(--ui-card);border:none;border-radius:22px;box-shadow:0 8px 0 rgba(216,140,105,.28),0 14px 28px rgba(180,100,70,.16)}
  .galItem img{background:#ffe9d6}
  .galLocked{color:rgba(198,90,65,.45);background:linear-gradient(160deg,#ffe9d6,#ffd9c4)}
  .galCap{color:var(--ui-ink);padding:9px 16px 11px}
  .galCap small{color:var(--ui-accent)}
  .galCap rt,#galCap rt{color:#d98a6b}
  #galView{background:rgba(255,240,226,.96)}
  #galImg{border-radius:18px;box-shadow:0 18px 44px rgba(180,100,70,.3)}
  #galCap{color:var(--ui-ink)}
  #slotPager button,#galPager button{color:var(--ui-ink);background:rgba(255,250,243,.94);
    border:1.5px solid rgba(198,90,65,.28);border-radius:999px;padding:7px 16px;box-shadow:0 3px 0 rgba(198,90,65,.16)}
  #slotPager button:hover:not(:disabled),#galPager button:hover:not(:disabled){background:#fff;border-color:var(--ui-accent)}
  #slotPager button.on,#galPager button.on{background:var(--ui-accent2);border-color:var(--ui-accent2);color:#fff}
  #slotPageLabel,#galPageLabel{color:var(--ui-accent);font-weight:700}
  #slots h2{color:var(--ui-ink);font-family:"Shippori Mincho",serif;letter-spacing:.14em}
  #slots .hint{color:#a06a55}
  .slot{background:var(--ui-card);border:none;border-radius:22px;color:var(--ui-ink);
    box-shadow:0 8px 0 rgba(216,140,105,.28),0 14px 28px rgba(180,100,70,.16)}
  .slot:hover{border-color:transparent}
  .slot .thumb{background:#ffe9d6}
  .slot .thumb .empty{color:rgba(160,106,85,.6)}
  .slot .meta .no{color:var(--ui-accent)}
  .slot .meta .sub2{color:#a06a55}
  #settings h2{color:var(--ui-ink)}
  #settings .ssub{color:var(--ui-accent)}
  .srow .sid{color:var(--ui-accent)}
  .srow .sval{color:#a06a55}
  .srow input[type=range]{accent-color:var(--ui-accent2)}
  .stoggle button,.savebtns button{background:rgba(255,250,243,.94);border:1.5px solid rgba(198,90,65,.28);
    color:var(--ui-ink);border-radius:999px;box-shadow:0 3px 0 rgba(198,90,65,.14)}
  .stoggle button.on{background:var(--ui-accent2);border-color:var(--ui-accent2);color:#fff}
  #backlog .row{border-left-color:var(--ui-accent2);border-bottom-color:rgba(198,90,65,.18)}
  #backlog .bn{color:var(--ui-accent)}
  #backlog .bj{color:var(--ui-ink)}
  #backlog .bi{color:#a06a55}
  #backlog .bj rt{color:#d98a6b}
  .musItem{background:rgba(255,250,243,.92);border:1.5px solid rgba(198,90,65,.2);
    border-left:4px solid rgba(217,106,79,.4);border-radius:16px;color:var(--ui-ink);
    box-shadow:0 4px 0 rgba(216,140,105,.2)}
  .musItem:hover,.musItem:active{background:#fff;border-color:var(--ui-accent)}
  .musItem.playing{border-left-color:#ff5d7e;background:#fff1e6}
  .musItem .mplay{color:var(--ui-accent)}
  .musItem .mid2{color:var(--ui-accent)}
  #nameModal,#exitModal{background:rgba(255,233,214,.72)!important;backdrop-filter:blur(4px)}
  .nameCard{background:linear-gradient(160deg,#fffaf3,#ffefe0);border:1.5px solid rgba(198,90,65,.3);
    border-top:5px solid var(--ui-accent2);border-radius:24px;color:var(--ui-ink);
    box-shadow:0 10px 0 rgba(216,140,105,.3),0 26px 60px rgba(180,100,70,.3)}
  .nameId{color:var(--ui-accent)}
  .nameCard label{color:#8a5a48}
  .nameCard input{background:#fff;border:1.5px solid rgba(198,90,65,.3);color:var(--ui-ink);border-radius:12px}
  .nameCard input:focus{border-color:var(--ui-accent2)}
  .nameHint{color:#a06a55}
  #btnNameOk{color:var(--ui-ink);border-bottom-color:rgba(198,90,65,.3)}
  #btnNameOk .mid,#btnNameDefault .mid{color:var(--ui-accent)}
  #btnNameDefault{color:#8a5a48}
  #btnNameClose{color:#a06a55}
  #btnNameClose:active{background:rgba(198,90,65,.12)}
  .nameError{color:#c0392b}
  #eyecatch{background:
      radial-gradient(circle at 16% 24%,rgba(255,183,197,.4) 0 8px,transparent 9px),
      radial-gradient(circle at 82% 70%,rgba(255,183,197,.35) 0 7px,transparent 8px),
      radial-gradient(ellipse 60% 45% at 88% 100%,rgba(255,190,160,.55),transparent 70%),
      linear-gradient(160deg,#fff6ea,#ffe9d6 60%,#ffdcc4)}
  #eyeJp{color:var(--ui-ink)}
  #eyeJp rt{color:#d98a6b}
  #eyeId{color:var(--ui-accent)}
  .ghostbtn{background:rgba(255,250,243,.94);border:1.5px solid rgba(198,90,65,.4);color:var(--ui-ink);
    border-radius:999px;font-weight:700;box-shadow:0 4px 0 rgba(198,90,65,.2)}
  .bigbtn{background:var(--ui-accent2);border:none;border-radius:999px;box-shadow:0 5px 0 rgba(160,64,40,.4)}
  #toast{background:#fffaf3;border:1.5px solid rgba(198,90,65,.4);color:var(--ui-ink);
    box-shadow:0 8px 24px rgba(180,100,70,.28)}
  #endScreen{background:linear-gradient(to top,rgba(255,233,214,.92),rgba(255,240,226,.55) 60%,rgba(255,240,226,.25))}
  #endScreen .chap,#endScreen .sub{color:var(--ui-ink);text-shadow:none}
  #endScreen .chapid{color:var(--ui-accent)}
  #endScreen .note{color:#a06a55}
  #endScreen.bad{background:rgba(240,236,238,.88);backdrop-filter:grayscale(.55) brightness(1.02)}
  #endScreen.bad #endTitle{color:#4a5568;text-shadow:0 0 18px rgba(150,170,200,.5)}
  #endHint summary{color:var(--ui-ink);background:rgba(255,250,243,.94);border:1.5px solid rgba(198,90,65,.35);border-radius:999px}
  #endHint .hi{color:var(--ui-accent)}
  #endHintBody{color:#8a5a48}

  /* Gallery disamakan dengan preview opsi A: header/filter rata kiri,
     card panoramik lebar, caption JP + Indonesia besar dan utuh. */
  #gallery{padding:clamp(14px,3.2vh,24px) clamp(18px,2.5vw,32px) clamp(10px,2.4vh,18px);
    background:
      radial-gradient(ellipse 18px 9px at 8% 16%,rgba(255,183,197,.5) 0 55%,transparent 56%),
      radial-gradient(ellipse 15px 8px at 22% 8%,rgba(255,183,197,.42) 0 55%,transparent 56%),
      radial-gradient(ellipse 17px 9px at 43% 13%,rgba(255,196,205,.38) 0 55%,transparent 56%),
      radial-gradient(ellipse 14px 8px at 66% 7%,rgba(255,183,197,.4) 0 55%,transparent 56%),
      radial-gradient(ellipse 19px 10px at 88% 18%,rgba(255,183,197,.45) 0 55%,transparent 56%),
      radial-gradient(ellipse 16px 8px at 14% 82%,rgba(255,183,197,.42) 0 55%,transparent 56%),
      radial-gradient(ellipse 18px 9px at 52% 92%,rgba(255,183,197,.4) 0 55%,transparent 56%),
      radial-gradient(ellipse 15px 8px at 82% 84%,rgba(255,183,197,.45) 0 55%,transparent 56%),
      radial-gradient(ellipse 58% 48% at 92% 104%,rgba(255,176,140,.62),transparent 72%),
      radial-gradient(ellipse 52% 42% at 2% -4%,rgba(255,226,204,.9),transparent 72%),
      linear-gradient(160deg,#fff6ea 0%,#ffe9d6 52%,#ffd7ba 100%)}
  #gallery .galHead{margin-bottom:clamp(5px,1.1vh,9px)}
  #gallery .galJp{font-family:"Zen Maru Gothic","Hiragino Maru Gothic ProN","Noto Sans JP",sans-serif;
    font-size:clamp(30px,5.8vh,42px);font-weight:800;letter-spacing:.08em;line-height:1.05}
  #gallery .galId{display:block;font-size:clamp(10px,1.9vh,14px);font-weight:800;
    letter-spacing:.12em;margin-top:3px}
  #btnGalClose{min-width:clamp(96px,9vw,122px);padding:clamp(7px,1.5vh,11px) 26px;
    font-size:clamp(14px,2.2vh,16px)}
  #galFilters{justify-content:flex-start;gap:clamp(7px,1vw,12px);
    margin-bottom:clamp(9px,1.9vh,14px)}
  #galFilters button{min-width:clamp(92px,8.8vw,118px);padding:clamp(6px,1.25vh,9px) 22px;
    font-size:clamp(13px,2.1vh,15px);font-weight:800}
  #galGrid{max-width:none;margin:0;gap:clamp(10px,2.4vh,18px)}
  @media (orientation:portrait){#logoSub{white-space:normal;font-size:13px;letter-spacing:.18em;max-width:92vw}
    #cgImg{object-position:62% center}}
  .galItem{display:grid;grid-template-rows:minmax(0,1fr) auto;border-radius:22px;
    box-shadow:6px 7px 0 rgba(216,140,105,.28),0 14px 28px rgba(180,100,70,.14)}
  .galItem img{width:100%;height:100%;min-height:0;object-fit:contain;object-position:center}
  .galLocked{height:100%;min-height:0}
  .galCap{min-height:clamp(56px,9.8vh,72px);padding:clamp(7px,1.4vh,11px) 18px clamp(8px,1.5vh,12px);
    font-size:clamp(16px,2.85vh,21px);font-weight:800;line-height:1.28;
    white-space:normal;overflow:visible;overflow-wrap:break-word}
  .galCap small{display:block;margin-top:4px;font-size:clamp(9.5px,1.6vh,11.5px);
    font-weight:800;line-height:1.35;letter-spacing:.055em;white-space:normal;
    overflow:visible;overflow-wrap:break-word}
  #galPager{justify-content:flex-end;gap:7px;margin-top:clamp(7px,1.6vh,12px)}
  #galPageLabel{display:none}
  #btnGalPrev,#btnGalNext{background:transparent;border:none;box-shadow:none;
    padding:6px 8px;font-size:14px;font-weight:800}
  #btnGalPrev:hover:not(:disabled),#btnGalNext:hover:not(:disabled){background:transparent}
  #galPageNums{gap:5px}
  #galPageNums button{min-width:34px;padding:6px 10px;font-size:13px;font-weight:800}
  @media (max-height:520px){
    #gallery{padding:10px 18px 8px}
    #gallery .galHead{margin-bottom:4px}
    #gallery .galJp{font-size:27px}
    #gallery .galId{font-size:9.5px;margin-top:1px}
    #btnGalClose{min-width:92px;padding:6px 20px;font-size:13px}
    #galFilters{gap:7px;margin-bottom:8px}
    #galFilters button{min-width:88px;padding:5px 16px;font-size:12.5px}
    #galGrid{gap:10px}
    .galCap{min-height:50px;padding:6px 13px 7px;font-size:15px;line-height:1.22}
    .galCap small{font-size:9px;margin-top:2px;line-height:1.3}
    #galPager{margin-top:6px}
    #btnGalPrev,#btnGalNext{padding:4px 6px;font-size:12.5px}
    #galPageNums button{min-width:30px;padding:4px 8px;font-size:12px}
  }

  /* Bahasa UI: hanya bahasa terpilih yang tampil */
  body.lang-jp .mid,body.lang-jp .sid,body.lang-jp .nameId{display:none!important}
  body.lang-id .mjp,body.lang-id .sjp,body.lang-id .nameJp{display:none!important}
  body.lang-id .menubtn .mid{font-size:clamp(19px,4.6dvh,25px);font-weight:800;
    letter-spacing:.06em;color:#fff;text-transform:none;margin-top:0;line-height:1.3}
  body.lang-id .srow .sid{font-size:16px;font-weight:700;letter-spacing:.02em;
    text-transform:none;margin-top:0}
  .meter .mlabel,.meter .msub{display:block!important}
  body.lang-id .nameId{font-family:inherit;font-size:24px;font-weight:800;
    letter-spacing:.02em;text-transform:none;color:var(--ui-ink);margin:0 0 20px}
  #eyeId{font-size:13px;font-weight:700;letter-spacing:.32em}
  body.lang-jp .galCap{font-family:"Zen Maru Gothic","Hiragino Maru Gothic ProN",sans-serif}
  /* Toggle bahasa card Gallery + Save/Load (terpisah dari bahasa UI) */
  .galHeadBtns{display:flex;gap:8px;align-items:flex-start}
  .cardLangBtn{background:var(--ui-card);border:1.5px solid var(--ui-accent);color:var(--ui-ink);
    border-radius:999px;padding:clamp(7px,1.5vh,11px) 18px;font-size:clamp(13px,2vh,15px);
    font-weight:800;cursor:pointer;white-space:nowrap}
  #gallery.card-jp .galCap{font-family:"Zen Maru Gothic","Hiragino Maru Gothic ProN",sans-serif}

</style>
</head>
<body>
<div id="stage">
  <img id="bgImg" class="layer" alt="">
  <img id="cgImg" class="layer" alt="">
  <div id="rainFx"></div>
  <div id="fxOverlay"></div>
  <div id="shade"></div><div id="fade"></div>
  <div id="spriteWrap" class="hidden"><div id="spriteSway">
    <img id="spriteA" class="sprite" alt=""><img id="spriteB" class="sprite" alt="" style="opacity:0"><img id="spriteBlink" class="sprite" alt="" style="opacity:0;transition:opacity .06s linear;clip-path:ellipse(18% 7% at 50% 22%)">
  </div></div>

  <div id="meters">
    <div class="meter" id="meterLove">
      <div class="icon"><svg viewBox="0 0 40 40"><defs><clipPath id="heartClip"><path d="M20 35S4 24.5 4 13.8C4 8.6 7.8 5 12.2 5c3 0 5.6 1.7 7.8 4.4C22.2 6.7 24.8 5 27.8 5 32.2 5 36 8.6 36 13.8 36 24.5 20 35 20 35z"/></clipPath></defs>
      <path d="M20 35S4 24.5 4 13.8C4 8.6 7.8 5 12.2 5c3 0 5.6 1.7 7.8 4.4C22.2 6.7 24.8 5 27.8 5 32.2 5 36 8.6 36 13.8 36 24.5 20 35 20 35z" fill="rgba(255,244,238,.22)"/>
      <rect id="fillLove" x="0" y="32" width="40" height="8" fill="#ff5d7e" clip-path="url(#heartClip)"/>
      <path d="M20 35S4 24.5 4 13.8C4 8.6 7.8 5 12.2 5c3 0 5.6 1.7 7.8 4.4C22.2 6.7 24.8 5 27.8 5 32.2 5 36 8.6 36 13.8 36 24.5 20 35 20 35z" fill="none" stroke="rgba(255,255,255,.8)" stroke-width="1.6"/></svg></div>
      <div class="mlabel">好感度</div><div class="msub">Kedekatan</div></div>
    <div class="meter" id="meterTrust">
      <div class="icon"><svg viewBox="0 0 40 40"><defs><clipPath id="shieldClip"><path d="M20 3l13 4.5V19c0 8.4-5.4 14.6-13 18C12.4 33.6 7 27.4 7 19V7.5L20 3z"/></clipPath></defs>
      <path d="M20 3l13 4.5V19c0 8.4-5.4 14.6-13 18C12.4 33.6 7 27.4 7 19V7.5L20 3z" fill="rgba(255,244,238,.22)"/>
      <rect id="fillTrust" x="0" y="32" width="40" height="8" fill="#2fbfa5" clip-path="url(#shieldClip)"/>
      <path d="M20 3l13 4.5V19c0 8.4-5.4 14.6-13 18C12.4 33.6 7 27.4 7 19V7.5L20 3z" fill="none" stroke="rgba(255,255,255,.8)" stroke-width="1.6"/></svg></div>
      <div class="mlabel">信頼度</div><div class="msub">Kepercayaan</div></div>
  </div>
  <div id="tools">
    <button class="tbtn" id="btnId">ID</button>
    <button class="tbtn" id="btnAuto">Auto</button>
    <button class="tbtn" id="btnSkip">Skip</button>
    <button class="tbtn" id="btnBacklog">Log</button>
    <button class="tbtn" id="btnSave">Save</button>
    <button class="tbtn" id="btnLoad">Load</button>
    <button class="tbtn" id="btnSound">🔊</button>
    <button class="tbtn" id="btnSettings">⚙</button>
    <button class="tbtn" id="btnFull">⛶</button>
    <button class="tbtn" id="btnExit">Exit</button>
  </div>

  <div id="dialog"><div id="name"></div><div id="jp"></div><div id="id"></div><div id="next">▼</div></div>
  <div id="choices"></div>
  <div id="backlog"></div>
  <div id="slots"><button class="cardLangBtn" id="btnSlotCardLang" style="position:absolute;top:12px;left:16px;z-index:2" aria-label="Ganti bahasa card">ID</button><button class="ghostbtn" id="btnSlotsClose" style="position:absolute;top:12px;right:16px;margin:0;z-index:2">Back</button><h2 id="slotsTitle">セーブ</h2><div class="hint" id="slotsHint"></div><div id="slotGrid"></div><div id="slotPager"><button id="btnSlotPrev" aria-label="Previous page">‹ Prev</button><div id="slotPageNums"></div><span id="slotPageLabel"></span><button id="btnSlotNext" aria-label="Next page">Next ›</button></div></div>
  <div id="settings"><h2 id="settingsTitle">Pengaturan</h2><div class="ssub" style="display:none"></div>
    <div class="srow"><div class="slab"><div class="sjp">言語</div><div class="sid">Bahasa UI</div></div>
      <div class="stoggle"><button id="setLangJp">日本語</button><button id="setLangId">Indonesia</button></div></div>
    <div class="srow"><div class="slab"><div class="sjp">文字速度</div><div class="sid">Kecepatan teks</div></div><input type="range" id="set-textSpeed" min="0" max="100"><div class="sval" id="val-textSpeed"></div></div>
    <div class="srow"><div class="slab"><div class="sjp">オート速度</div><div class="sid">Jeda auto</div></div><input type="range" id="set-autoDelay" min="0" max="100"><div class="sval" id="val-autoDelay"></div></div>
    <div class="srow"><div class="slab"><div class="sjp">BGM</div><div class="sid">Musik</div></div><input type="range" id="set-bgmVol" min="0" max="100"><div class="sval" id="val-bgmVol"></div></div>
    <div class="srow"><div class="slab"><div class="sjp">環境音</div><div class="sid">Suara latar</div></div><input type="range" id="set-ambVol" min="0" max="100"><div class="sval" id="val-ambVol"></div></div>
    <div class="srow"><div class="slab"><div class="sjp">ボイス</div><div class="sid">Suara Gahamama</div></div><input type="range" id="set-voiceVol" min="0" max="100"><div class="sval" id="val-voiceVol"></div></div>
    <div class="srow"><div class="slab"><div class="sjp">窓の濃さ</div><div class="sid">Ketebalan frame dialog</div></div><input type="range" id="set-dialogOpacity" min="20" max="100"><div class="sval" id="val-dialogOpacity"></div></div>
    <div class="srow"><div class="slab"><div class="sjp">翻訳</div><div class="sid">Terjemahan Indonesia</div></div>
      <div class="stoggle"><button id="setIdOn">Show</button><button id="setIdOff">Hide</button></div></div>
    <div class="srow"><div class="slab"><div class="sjp">振り仮名</div><div class="sid">Furigana di atas kanji</div></div>
      <div class="stoggle"><button id="setFuriOn">On</button><button id="setFuriOff">Off</button></div></div>
    <div class="srow"><div class="slab"><div class="sjp">振動</div><div class="sid">Getar / haptic</div></div>
      <div class="stoggle"><button id="setHapticOn">On</button><button id="setHapticOff">Off</button></div></div>
    <div class="srow"><div class="slab"><div class="sjp">セーブデータ</div><div class="sid">Ekspor / impor data simpan</div></div>
      <div class="savebtns"><button id="btnExportSave">Export</button><button id="btnImportSave">Import</button></div></div>
    <div class="srow"><div class="slab"><div class="sjp">音楽</div><div class="sid">Galeri BGM</div></div>
      <div class="savebtns"><button id="btnOpenMusic">BGM</button></div></div>
    <input type="file" id="importFile" accept=".json,application/json" style="display:none">
    <div style="text-align:center;margin-top:34px"><button class="ghostbtn" id="btnSettingsClose">Close</button></div></div>
  <div id="gallery" class="hidden"><div class="galHead">
    <div><div class="galJp">ギャラリー</div><div class="galId">Galeri CG · <span id="galCount"></span></div></div>
    <div class="galHeadBtns"><button class="cardLangBtn" id="btnGalCardLang" aria-label="Ganti bahasa card">ID</button><button id="btnGalClose">Close</button></div></div>
    <div id="galFilters"></div>
    <div id="galGrid"></div>
    <div id="galPager"><button id="btnGalPrev" aria-label="Previous page">‹ Prev</button><div id="galPageNums"></div><span id="galPageLabel"></span><button id="btnGalNext" aria-label="Next page">Next ›</button></div>
    <div id="galView" class="hidden"><img id="galImg"><div id="galCap"></div></div>
  </div>
  <div id="music" class="hidden"><div class="galHead">
    <div><div class="galJp" style="font-family:inherit">音楽</div><div class="galId">Galeri Musik · BGM</div></div>
    <button id="btnMusicClose">Close</button></div>
    <div id="musicList"></div>
  </div>
  <div id="nameModal" class="hidden"><div class="nameCard">
    <button id="btnNameClose" aria-label="Close">×</button>
    <div class="nameJp">あなたの名前は？</div><div class="nameId">Nama kamu siapa?</div>
    <label><span id="labelNameRomaji">Nama panggilan (romaji)</span><input id="inNameRomaji" maxlength="16" placeholder="Hikigaya"></label>
    <label><span id="labelNameJp">Nama dalam bahasa Jepang (opsional)</span><input id="inNameJp" maxlength="8" placeholder="比企谷"></label>
    <div class="nameHint" id="nameHint">Dia akan memanggilmu dengan nama ini + くん. Isi nama panggilan dulu untuk mulai, atau pakai nama bawaan Hikigaya.</div>
    <div class="nameError" id="nameError" role="alert">名前を入れてね · Isi nama panggilan dulu ya, atau pilih pakai nama Hikigaya di bawah.</div>
    <button id="btnNameOk" aria-disabled="true">Start</button>
    <button id="btnNameDefault">Use Hikigaya</button>
  </div></div>
  <div id="eyecatch"><div id="eyeJp"></div><div id="eyeId"></div></div>
  <div id="toast"></div>

  <div class="screen" id="titleScreen">
    <h1 class="logo">雨宿りの隣</h1>
    <div class="logosub" id="logoSub">Di Sebelahku Saat Berteduh</div>
    <div class="menurow">
      <button class="menubtn" id="btnStart"><span class="mjp">はじめる</span><span class="mid">Mulai</span></button>
      <button class="menubtn" id="btnContinue" style="display:none"><span class="mjp">つづきから</span><span class="mid">Lanjutkan</span></button>
      <button class="menubtn" id="btnTitleLoad"><span class="mjp">ロード</span><span class="mid">Muat</span></button>
      <button class="menubtn" id="btnGallery"><span class="mjp">ギャラリー</span><span class="mid">Galeri</span></button>
      <button class="menubtn" id="btnTitleSettings"><span class="mjp">設定</span><span class="mid">Pengaturan</span></button>
    </div>
  </div>

  <div class="screen hidden" id="endScreen">
    <div id="endCard">
      <div class="chap" id="endTitle" style="font-size:clamp(24px,5vw,40px)">おわり</div>
      <div class="chapid" id="endSub">Terima kasih sudah main</div>
      <details id="endHint" class="hidden"><summary><span class="hj">💡 HINT ▾</span></summary><div id="endHintBody"></div></details>
      <div class="sub" id="endFeeling" style="margin-top:24px;max-width:620px;line-height:1.7"></div>
      <div class="note" id="endNote">Besok juga hujan. Kursi sebelah menunggumu.<br>Fan game gratis, bukan karya resmi.</div>
      <button class="bigbtn" id="btnAgain">Play Again</button>
    </div>
  </div>
</div>

<script>
const ASSETS = __ASSETS__;
const $ = id => document.getElementById(id);
$("bgImg").src = ASSETS.bg;
(function(){ /* wajah opener berubah sesuai progres tersimpan */
  let t=ASSETS.title;
  try{const d=JSON.parse(localStorage.getItem("vn-gahamama-auto")||"null");
    if(d&&d.state&&ASSETS.titles){
      const st=d.state;
      if(st.route==="routeRomance"&&ASSETS.titles.manja)t=ASSETS.titles.manja;
      else if(st.route==="routeMama"&&ASSETS.titles.mama)t=ASSETS.titles.mama;
      else if(st.route==="routeBad"&&ASSETS.titles.distant)t=ASSETS.titles.distant;
    }}catch(e){}
  $("cgImg").src=t||ASSETS.cg;
})();
$("cgImg").classList.add("show"); /* key visual opening di layar judul, bukan scene gameplay */

/* ---- audio: BGM piano + hujan + SFX sintesis ---- */
const rain = ASSETS.rain ? new Audio(ASSETS.rain) : null;
let bgm = ASSETS.bgm ? new Audio(ASSETS.bgm) : null;
let bgmAlt = ASSETS.bgm ? new Audio() : null;
let bgmDuck=1,ambDuck=1;
const AMB_GAIN={jangkrik:.5,hanabi:.55,hujan:1,kereta:.65,rumahJam:.9,dapur:.75,kafeRamai:.65,deptStoreAmb:.65,ombak:.8,akuarium:.8};
function ambVolume(){return SETTINGS.ambVol/100*(AMB_GAIN[curAmb]||1)*ambDuck}
if(rain)rain.loop=true; if(bgm)bgm.loop=true;
function bgmTarget(){return SETTINGS.bgmVol/100*bgmDuck}
function fadeDeck(a,toFn,ms,done){if(!a)return;clearInterval(a._fade);
  const from=a.volume,t0=Date.now();
  a._fade=setInterval(()=>{const k=Math.min(1,(Date.now()-t0)/ms);
    a.volume=Math.max(0,Math.min(1,from+(toFn()-from)*k));
    if(k>=1){clearInterval(a._fade);if(done)done()}},50)}
function armBgmLoop(a){if(!a||a._armed)return;a._armed=true;
  a.addEventListener("timeupdate",()=>{if(a!==bgm||a._looping||!a.duration)return;
    if(a.duration-a.currentTime<3){a._looping=true;const old=a,next=bgmAlt;
      next.src=old.src;next.loop=true;next.currentTime=0;next.volume=0;
      bgm=next;bgmAlt=old;armBgmLoop(next);
      if(soundOn)next.play().catch(()=>{});
      fadeDeck(next,bgmTarget,2800);fadeDeck(old,()=>0,2800,()=>{old.pause();old._looping=false})}})}
function setBgmSrc(src){if(!bgm)return;if(bgmAlt)bgmAlt.pause();
  bgm.src=src;bgm.loop=true;bgm.volume=bgmTarget();armBgmLoop(bgm)}
let playingBgmKey=null;
function switchBgm(key,force,hard){if(!bgm||!ASSETS.bgms||!ASSETS.bgms[key])return;
  if(key===playingBgmKey&&!force){if(soundOn&&bgm.paused)bgm.play().catch(()=>{});return} /* lagu sama: lanjut, jangan restart */
  playingBgmKey=key;
  const old=bgm,next=bgmAlt;next.src=ASSETS.bgms[key];next.loop=true;
  next.currentTime=0;bgm=next;bgmAlt=old;armBgmLoop(next);
  if(hard){/* setelah eyecatch: deck lama mati total, tidak crossfade bocor */
    clearInterval(old._fade);old.pause();old.volume=0;
    clearInterval(next._fade);next.volume=bgmTarget();
  }else next.volume=0;
  if(soundOn&&(state.started||force))next.play().catch(()=>{});
  if(!hard){fadeDeck(next,bgmTarget,1400);fadeDeck(old,()=>0,1400,()=>old.pause())}}
armBgmLoop(bgm);
let soundOn=true, actx=null;
function safeParse(key,fallback){try{const v=JSON.parse(localStorage.getItem(key)||"null");
  return v==null?fallback:v}catch(e){return fallback}}
const SETTINGS=Object.assign({textSpeed:60,autoDelay:50,bgmVol:50,ambVol:32,voiceVol:95,dialogOpacity:78,haptic:1,furigana:1,lang:"id",showId:1,soundOn:1},
  safeParse("vn-gahamama-settings",{}));
[["textSpeed",0,100],["autoDelay",0,100],["bgmVol",0,100],["ambVol",0,100],
 ["voiceVol",0,100],["dialogOpacity",20,100]].forEach(([k,lo,hi])=>{
  SETTINGS[k]=Number.isFinite(+SETTINGS[k])?Math.max(lo,Math.min(hi,+SETTINGS[k])):50});
SETTINGS.haptic=SETTINGS.haptic?1:0;SETTINGS.furigana=SETTINGS.furigana?1:0;
SETTINGS.lang=SETTINGS.lang==="jp"?"jp":"id";soundOn=SETTINGS.soundOn!==0;
function applySettings(){
  try{localStorage.setItem("vn-gahamama-settings",JSON.stringify(SETTINGS))}catch(e){}
  if(bgm)bgm.volume=bgmTarget();
  if(rain)rain.volume=ambVolume();const d=$("dialog");if(d)d.style.background=`rgba(24,15,11,${SETTINGS.dialogOpacity/100})`;
  ["textSpeed","autoDelay","bgmVol","ambVol","voiceVol","dialogOpacity"].forEach(k=>{
    const el=$("set-"+k); if(el)el.value=SETTINGS[k];
    const v=$("val-"+k); if(v)v.textContent=SETTINGS[k];});
  $("setFuriOn").classList.toggle("on",!!SETTINGS.furigana);
  $("setFuriOff").classList.toggle("on",!SETTINGS.furigana);
  $("setHapticOn").classList.toggle("on",!!SETTINGS.haptic);
  $("setHapticOff").classList.toggle("on",!SETTINGS.haptic);
  $("setIdOn").classList.toggle("on",state.showId);
  $("setIdOff").classList.toggle("on",!state.showId);
  $("setLangJp").classList.toggle("on",SETTINGS.lang==="jp");
  $("setLangId").classList.toggle("on",SETTINGS.lang==="id");
  applyLanguage();
}
function uiText(jp,id){return SETTINGS.lang==="jp"?jp:id}
/* Bahasa teks card Gallery + Save/Load: default ikut bahasa UI,
   pilihan toggle disimpan terpisah dan persist. */
let cardLangChoice=null;
try{const v=localStorage.getItem("vn-gahamama-cardLang");
  if(v==="jp"||v==="id")cardLangChoice=v}catch(e){}
function cardLangNow(){return cardLangChoice||SETTINGS.lang}
function cardText(jp,id){return cardLangNow()==="jp"?jp:id}
function syncCardLangBtns(){const jp=cardLangNow()==="jp";
  ["btnGalCardLang","btnSlotCardLang"].forEach(id=>{const b=$(id);
    if(b){b.textContent=jp?"日本語":"Indonesia";
      b.setAttribute("aria-label",jp?"カードの言語を切り替え":"Ganti bahasa card")}});
  const g=$("gallery");if(g)g.classList.toggle("card-jp",jp)}
function toggleCardLang(){cardLangChoice=cardLangNow()==="jp"?"id":"jp";
  try{localStorage.setItem("vn-gahamama-cardLang",cardLangChoice)}catch(e){}
  syncCardLangBtns();
  if(typeof openGallery==="function"&&!$("gallery").classList.contains("hidden"))
    openGallery(galPage,galFilter);
  if(typeof openSlots==="function"&&$("slots").classList.contains("show"))
    openSlots(slotsMode,slotsPage)}
function applyLanguage(){
  const jp=SETTINGS.lang==="jp";
  document.documentElement.lang=jp?"ja":"id";
  document.body.classList.toggle("lang-jp",jp);
  document.body.classList.toggle("lang-id",!jp);
  const set=(id,jpText,idText)=>{const el=$(id);if(el)el.textContent=uiText(jpText,idText)};
  set("logoSub","隣の席で、雨宿り","Di Sebelahku Saat Berteduh");
  set("btnAuto","オート","Auto");set("btnSkip","スキップ","Lewati");
  set("btnBacklog","ログ","Log");set("btnSave","セーブ","Simpan");
  set("btnLoad","ロード","Muat");set("btnExit","終了","Keluar");
  set("btnId","翻訳","Terjemahan");
  set("btnSlotsClose","戻る","Kembali");
  set("btnSlotPrev","‹ 前へ","‹ Sebelumnya");set("btnSlotNext","次へ ›","Berikutnya ›");
  set("settingsTitle","設定","Pengaturan");
  set("setIdOn","表示","Tampil");set("setIdOff","非表示","Sembunyi");
  set("setFuriOn","オン","Nyala");set("setFuriOff","オフ","Mati");
  set("setHapticOn","オン","Nyala");set("setHapticOff","オフ","Mati");
  set("btnExportSave","書き出し","Ekspor");set("btnImportSave","読み込み","Impor");
  set("btnSettingsClose","閉じる","Tutup");
  set("btnGalClose","閉じる","Tutup");
  set("btnGalPrev","‹ 前へ","‹ Sebelumnya");set("btnGalNext","次へ ›","Berikutnya ›");
  set("btnMusicClose","閉じる","Tutup");
  set("labelNameRomaji","呼び名（ローマ字）","Nama panggilan (romaji)");
  set("labelNameJp","日本語の名前（任意）","Nama dalam bahasa Jepang (opsional)");
  set("nameHint","この名前＋「くん」で呼ばれます。呼び名を入れるか、比企谷のまま始めてください。",
      "Dia akan memanggilmu dengan nama ini + くん. Isi nama panggilan dulu untuk mulai, atau pakai nama bawaan Hikigaya.");
  set("nameError","名前を入れてね","Isi nama panggilan dulu ya, atau pilih pakai nama Hikigaya di bawah.");
  set("btnNameOk","はじめる","Mulai");set("btnNameDefault","比企谷のまま","Pakai Hikigaya");
  set("btnAgain","もう一度","Main Lagi");
  const endNote=$("endNote");
  if(endNote)endNote.innerHTML=uiText(
    "明日も雨。隣の席が待っている。<br>無料のファンゲームです。公式作品ではありません。",
    "Besok juga hujan. Kursi sebelah menunggumu.<br>Fan game gratis, bukan karya resmi.");
  set("exitHint","進行状況は自動で保存されます。明日も雨、隣の席が待っています。",
      "Progres tersimpan otomatis. Besok juga hujan, kursi sebelah menunggumu.");
  set("btnExitStay","戻る","Tetap di Sini");set("btnExitYes","終了する","Keluar");
  const galTitle=document.querySelector("#gallery .galJp");
  if(galTitle)galTitle.textContent=uiText("ギャラリー","Galeri");
  const galSub=document.querySelector("#gallery .galId");
  if(galSub){const count=$("galCount")?$("galCount").textContent:"";
    galSub.innerHTML=uiText("CGギャラリー · ","Galeri CG · ")+'<span id="galCount"></span>';
    $("galCount").textContent=count}
  const musicTitle=document.querySelector("#music .galJp");
  if(musicTitle)musicTitle.textContent=uiText("音楽","Musik");
  const musicSub=document.querySelector("#music .galId");
  if(musicSub)musicSub.textContent=uiText("BGMギャラリー","Galeri BGM");
  if(typeof openGallery==="function"&&!$("gallery").classList.contains("hidden"))
    openGallery(galPage,galFilter);
  if(typeof openSlots==="function"&&$("slots").classList.contains("show"))
    openSlots(slotsMode,slotsPage);
  if(typeof openMusic==="function"&&!$("music").classList.contains("hidden"))openMusic();
  syncCardLangBtns();
}
function startAudio(){ if(!soundOn||!state.started||eyeHold)return;
  [rain,bgm].forEach(a=>{if(a){a.muted=false;if(a.paused)a.play().catch(()=>{})}});
}
/* title menu: BGM kafe hujan + ambience hujan diputar; tombol Music tidak ditampilkan */
function playTitleAudio(){
  if(!soundOn||state.started||document.body.classList.contains("playing")||
     document.body.classList.contains("ended")||$("titleScreen").classList.contains("hidden"))return;
  pendingBgm=null;
  if(rain&&ASSETS.ambs&&ASSETS.ambs.hujan){
    if(curAmb!=="hujan"){curAmb="hujan";rain.src=ASSETS.ambs.hujan;rain.loop=true}
    rain.muted=false;rain.volume=ambVolume();
    if(rain.paused)rain.play().catch(()=>{});
  }
  if(bgm&&ASSETS.bgms&&ASSETS.bgms.rainy){
    sceneBgm="rainy";
    if(curBgm&&curBgm!=="rainy"){curBgm="rainy";switchBgm("rainy",true)}
    else{curBgm="rainy";bgm.muted=false;bgm.loop=true;bgm.volume=bgmTarget();
      if(bgm.paused)bgm.play().catch(()=>{})}
  }
}
let voiceAudio=null,voiceTimer=null;
function stopVoice(){clearTimeout(voiceTimer);if(voiceAudio){voiceAudio.pause();voiceAudio=null}
  bgmDuck=1;ambDuck=1;if(bgm)bgm.volume=bgmTarget();if(rain)rain.volume=ambVolume()}
const NAME_VOICES=new Set(["ara-hikigaya","mou","nee-hikigaya"]); /* amayadori tanpa nama, selalu bunyi */
const NAME_VOICE_FALLBACK={"ara-hikigaya":"ara","nee-hikigaya":"nee","mou":"mou-only"};
function playVoice(name){ if(!soundOn||!name)return;
  if(NAME_VOICES.has(name)&&state.playerJp!=="比企谷")name=NAME_VOICE_FALLBACK[name]; /* nama custom: jangan ucap Hikigaya, ganti frasa netral */
  if(!name||!ASSETS.voices||!ASSETS.voices[name])return;
  if(voiceAudio)voiceAudio.pause();
  voiceAudio=new Audio(ASSETS.voices[name]); voiceAudio.volume=SETTINGS.voiceVol/100;
  bgmDuck=.45;ambDuck=.45;if(bgm)bgm.volume=bgmTarget();if(rain)rain.volume=ambVolume();
  const done=()=>{bgmDuck=1;ambDuck=1;if(bgm)bgm.volume=bgmTarget();if(rain)rain.volume=ambVolume()};
  voiceAudio.onended=done;
  voiceAudio.play().catch(done); }
function sfx(kind){ if(!soundOn)return;
  try{ actx=actx||new (window.AudioContext||window.webkitAudioContext)();
    const t=actx.currentTime, o=actx.createOscillator(), g=actx.createGain();
    o.connect(g);g.connect(actx.destination);
    if(kind==="blip"){o.frequency.value=880;g.gain.setValueAtTime(.035,t);g.gain.exponentialRampToValueAtTime(.0001,t+.07);o.start(t);o.stop(t+.08)}
    else if(kind==="select"){o.frequency.setValueAtTime(660,t);o.frequency.exponentialRampToValueAtTime(990,t+.12);
      g.gain.setValueAtTime(.06,t);g.gain.exponentialRampToValueAtTime(.0001,t+.18);o.start(t);o.stop(t+.2)}
    else if(kind==="chime"){o.type="sine";o.frequency.setValueAtTime(1318,t);o.frequency.setValueAtTime(1760,t+.09);
      g.gain.setValueAtTime(.05,t);g.gain.exponentialRampToValueAtTime(.0001,t+.4);o.start(t);o.stop(t+.42)}
    else if(kind==="bell"){o.type="sine";o.frequency.value=1568;
      g.gain.setValueAtTime(.07,t);g.gain.exponentialRampToValueAtTime(.0001,t+.9);o.start(t);o.stop(t+.95)}
    else if(kind==="doorbell"){o.type="sine";o.frequency.setValueAtTime(987,t);
      o.frequency.setValueAtTime(739,t+.16);g.gain.setValueAtTime(.06,t);
      g.gain.exponentialRampToValueAtTime(.0001,t+.55);o.start(t);o.stop(t+.6)}
    else if(kind==="intercom"){o.type="square";o.frequency.value=440;
      g.gain.setValueAtTime(.025,t);g.gain.setValueAtTime(.025,t+.28);
      g.gain.exponentialRampToValueAtTime(.0001,t+.34);o.start(t);o.stop(t+.36)}
    else if(kind==="message"){o.type="sine";o.frequency.setValueAtTime(1318,t);
      o.frequency.setValueAtTime(1760,t+.1);g.gain.setValueAtTime(.045,t);
      g.gain.exponentialRampToValueAtTime(.0001,t+.32);o.start(t);o.stop(t+.35)}
    else if(kind==="clap"){o.type="triangle";o.frequency.setValueAtTime(1800,t);
      [0,.14,.28].forEach(d=>{g.gain.setValueAtTime(.05,t+d);
        g.gain.exponentialRampToValueAtTime(.0001,t+d+.09)});
      o.start(t);o.stop(t+.42)}
    else if(kind==="key"){o.type="sine";o.frequency.setValueAtTime(2637,t);
      o.frequency.setValueAtTime(3135,t+.07);g.gain.setValueAtTime(.04,t);
      g.gain.exponentialRampToValueAtTime(.0001,t+.3);o.start(t);o.stop(t+.32)}
    else if(kind==="candle"){o.type="sine";o.frequency.setValueAtTime(523,t);
      o.frequency.exponentialRampToValueAtTime(392,t+.3);g.gain.setValueAtTime(.03,t);
      g.gain.exponentialRampToValueAtTime(.0001,t+.4);o.start(t);o.stop(t+.42)}
  }catch(e){}
}

/* ---- naskah: node graph ---- */
/* t: narasi/dialog | expr: ekspresi sprite | cg: tampilkan CG | fx: efek meter | choice */
const N = [
 {eyecatch:"第一章　雨宿り",eyecatchId:"Chapter 1 — Berteduh dari Hujan",bg:"kafeHujan",jp:"夕方六時。雨は、まだ止む気配がなかった。",id:"Jam enam sore. Hujan belum ada tanda-tanda bakal reda.",hideSprite:true},
 {jp:"傘を忘れた日に限って、こうなる。",id:"Justru di hari aku lupa bawa payung, jadinya begini."},
 {jp:"駅前のカフェに逃げ込んだら、店内はほぼ満席だった。",id:"Aku buru-buru masuk ke kafe depan stasiun buat berteduh, ternyata hampir penuh."},
 {jp:"窓の外で、彼女が雨を見上げていた。",id:"Di luar jendela, dia sedang menengadah memandangi hujan.",cg:"scene1",hideSprite:true},
 {jp:"しばらく見とれていたら、彼女がこちらに気づいて、小さく手を振った。",id:"Aku terpaku menatapnya, sampai dia sadar dan melambai kecil ke arahku.",cg:"scene1",hideSprite:true},
 {jp:"彼女は軒先で傘の水を切って、ドアを押した。",id:"Dia mengibaskan air dari payungnya di bawah atap, lalu mendorong pintu.",hideSprite:true},
 {jp:"ベルの音が、店内に小さく響いた。",id:"Suara bel berdenting kecil di dalam kafe."},
 {jp:"濡れた肩をハンカチで拭いながら、彼女は店内を見回した。",id:"Sambil mengusap bahunya yang basah dengan saputangan, dia memandang sekeliling kafe."},
 {jp:"満席の店内。窓際の私の隣の席だけが空いていた。",id:"Kafe penuh. Satu-satunya kursi yang kosong cuma yang di sebelahku, dekat jendela.",cg:true},
 {jp:"空席を探す彼女の視線が、私の隣で止まった。",id:"Pandangannya yang mencari kursi kosong berhenti di kursi sebelahku."},
 {jp:"彼女も、同じことに気づいたらしい。",id:"Sepertinya dia juga sadar."},
 {jp:"彼女の視線が、その席と、私の顔のあいだを行き来した。",id:"Pandangannya bolak-balik antara kursi itu dan wajahku."},
 {name:"由比ヶ浜さん",jp:"あら、比企谷くん。雨宿り？　隣、座ってもいい？",id:"Ara, Hikigaya-kun. Berteduh dari hujan? Boleh duduk di sebelah?",expr:"melambai",voice:"amayadori"},
 {jp:"「由比ヶ浜さん……。どうぞ、座ってください」",id:"“Yuigahama-san…. Silakan, duduk saja.”",expr:"lembut"},
 {jp:"桃色の髪を後ろでゆるくまとめた人。クリーム色のセーター。",id:"Rambut peach yang digulung longgar di belakang. Sweater warna krem.",expr:"lembut"},
 {jp:"あの笑顔、どこかで見たことがある。昔、近所に住んでいた同級生の母親だ。",id:"Senyum itu rasanya pernah kulihat. Dia ibunya teman sekelasku yang dulu tinggal di dekat rumahku."},
 {jp:"数回しか顔を合わせたことがないのに、その笑顔だけは妙に覚えていた。",id:"Padahal kami cuma bertemu beberapa kali, tapi senyumnya entah kenapa kuingat jelas."},
 {jp:"名前も顔も覚えている。でも、親しく話したことは一度もなかった。",id:"Nama dan wajahnya kuingat. Tapi kami nggak pernah ngobrol akrab sekalipun."},
 {jp:"卒業してから五年。私は仕事でこの街に移り、彼女も駅近くのマンションに引っ越したらしい。",id:"Lima tahun sejak lulus. Aku pindah ke kota ini karena kerja, katanya dia juga pindah ke apartemen dekat stasiun."},
 {jp:"会う理由もなく、ずっと会わなかった。",id:"Nggak ada alasan bertemu, jadi kami memang nggak pernah bertemu lagi."},
 {jp:"今日、雨が二人を同じカフェに閉じ込めただけだ。同級生の母親のはずなのに、若く見えた。",id:"Hari ini kami cuma kebetulan terjebak hujan di kafe yang sama. Padahal dia ibunya teman sekelasku, tapi terlihat muda."},
 {jp:"いや、どう見てもお姉さんにしか見えない。母親だなんて、信じられなかった。",id:"Nggak, dilihat bagaimana pun dia cuma terlihat seperti kakak perempuan. Rasanya nggak percaya dia sudah jadi ibu.",expr:"teasing"},
 {choice:[
   {jp:"「久しぶりですね」",id:"“Sudah lama ya.”",fx:{love:1,trust:1},goto:"c1a"},
   {jp:"「あ、はい」（スマホを見ながら）",id:"“Ah, iya.” (sambil lihat HP)",fx:{love:-1},goto:"c1b"},
   {jp:"「こんな偶然なら、雨も悪くないですね」",id:"“Kalau kebetulannya begini, hujan pun nggak buruk ya.”",fx:{trust:-1,force:1},goto:"c1c"}]},
 {label:"c1a",name:"由比ヶ浜さん",jp:"ふふ、覚えててくれたんだ。嬉しいな。",voice:"fufu",id:"Hehe, kamu masih ingat aku. Senang deh.",expr:"cheerful",goto:"s3"},
 {label:"c1b",name:"由比ヶ浜さん",jp:"……うん、ありがとう。お仕事の連絡？",id:"…iya, makasih. Lagi ada urusan kerjaan ya?",expr:"khawatir",goto:"s3",voice:"un"},
 {label:"c1c",name:"由比ヶ浜さん",jp:"あらあら、思い切って言うのね。……でも、そういうのは少しずつ、ね？",voice:"ara-ara",id:"Ara ara, berani juga kamu bilang begitu. …tapi yang kayak gitu pelan-pelan aja, ya?",expr:"ara-ara",goto:"s3"},
 {label:"s3",name:"由比ヶ浜さん",jp:"比企谷くん、肩が濡れてるよ。はい、私のタオル。",id:"Bahumu basah, Hikigaya-kun. Nih, handukku.",expr:"lembut",voice:"nee-hikigaya"},
 {name:"由比ヶ浜さん",jp:"……あ、店のじゃないよ。私の。",id:"…ah, bukan punya kafe ya. Punyaku.",expr:"teasing",voice:"ehehe"},
 {jp:"彼女は温かいほうじ茶を二つ注文して、一つを私の前に置いた。",id:"Dia memesan dua hojicha hangat, lalu meletakkan satu di depanku.",expr:"lembut"},
 {jp:"聞いてもいないのに。……でも、ありがたい。",id:"Padahal aku nggak minta. …tapi, makasih banget."},
 {jp:"両手でカップを持つと、肩の力が少し抜けた。",id:"Saat memegang cangkir dengan dua tangan, bahuku sedikit rileks."},
 {name:"由比ヶ浜さん",jp:"お茶、少しずつでいいよ。熱いから、急がないで。",id:"Tehnya pelan-pelan saja. Masih panas, nggak usah buru-buru.",expr:"lembut",voice:"ii-yo"},
 {name:"由比ヶ浜さん",jp:"仕事、忙しいの？　目の下、ちょっと暗いよ。",id:"Kerjaan lagi sibuk ya? Bawah matamu agak gelap loh.",expr:"khawatir",voice:"nee-hikigaya"},
 {choice:[
   {jp:"「正直、最近ずっと疲れてて」",id:"“Jujur, belakangan ini aku capek terus.”",fx:{love:1,open:2},goto:"c2a"},
   {jp:"「大丈夫です。慣れてますから」",id:"“Nggak apa-apa. Udah biasa kok.”",fx:{open:-1},goto:"c2b"},
   {jp:"「心配してくれるんですか？　嬉しいな」",id:"“Khawatir sama aku? Seneng deh.”",fx:{love:1,force:1},goto:"c2c"}]},
 {label:"c2a",name:"由比ヶ浜さん",jp:"そっか。じゃあ今日は、雨が止むまで何も頑張らなくていいよ。",id:"Gitu ya. Kalau gitu hari ini, sampai hujan reda, nggak usah berusaha apa-apa dulu.",expr:"lembut",goto:"c2a2",voice:"ii-yo"},
 {label:"c2a2",name:"由比ヶ浜さん",jp:"ここでは、ただ座ってるだけでいいの。",id:"Di sini, duduk aja udah cukup.",expr:"ara-ara",goto:"s4"},
 {label:"c2b",name:"由比ヶ浜さん",jp:"ふーん。「大丈夫」って言う人ほど、大丈夫じゃないんだよ？",id:"Hmm. Orang yang bilang “nggak apa-apa” itu biasanya justru lagi nggak baik-baik aja, tahu?",expr:"teasing",goto:"s4"},
 {label:"c2c",name:"由比ヶ浜さん",jp:"もう、比企谷くんは。……心配くらい、させてよ。",voice:"mou",id:"Kamu ini ya, Hikigaya-kun. …setidaknya biarkan aku mengkhawatirkanmu.",expr:"malu",goto:"s4"},
 {label:"s4",jp:"雨の音とカップの音だけなのに、会話は意外と続いた。",id:"Meski cuma suara hujan dan denting cangkir, obrolan kami ternyata terus berlanjut.",expr:"tertawa"},
 {jp:"沈黙が怖くない相手なんて、久しぶりだった。",id:"Sudah lama aku nggak bertemu orang yang membuat diam bersamanya terasa nggak menakutkan."},
 {name:"由比ヶ浜さん",jp:"ねえ、雨が止むまで、ゆっくりしていってね。",id:"Hei, sampai hujan reda, santai saja di sini ya.",expr:"lembut",voice:"nee"},
 {jp:"高校生の頃、近所の家で出された甘くないお茶を、彼女は覚えていた。",id:"Dia mengingat teh tanpa gula yang dulu disuguhkan di rumah tetangga itu.",expr:"cheerful"},
 {name:"由比ヶ浜さん",jp:"比企谷くんはいつも、甘くないのが好きだったでしょ。",id:"Hikigaya-kun dari dulu suka yang nggak manis, kan?",expr:"teasing-grin",voice:"fufu"},
 {choice:[
   {jp:"「よく覚えてますね。嬉しいです」",id:"“Ingat aja ya. Aku senang.”",fx:{love:1,trust:1},goto:"c3a"},
   {jp:"「そうでしたっけ」",id:"“Masa sih?”",fx:{love:-1},goto:"c3b"},
   {jp:"「私のこと、ずっと見てたんですか」",id:"“Selama ini memperhatikan aku ya?”",fx:{trust:-1,force:1},goto:"c3c"}]},
 {label:"c3a",name:"由比ヶ浜さん",jp:"えへへ。……忘れるわけ、ないでしょ。",voice:"ehehe",id:"Ehehe. …mana mungkin aku lupa.",expr:"malu",fx:"heartbeat",goto:"s5"},
 {label:"c3b",name:"由比ヶ浜さん",jp:"……そっか。忘れちゃったんだ。",id:"…gitu ya. Kamu udah lupa ya.",expr:"sedih",fx:"cold",goto:"s5",voice:"zannen"},
 {label:"c3c",name:"由比ヶ浜さん",jp:"ち、違うよ！　たまたま覚えてただけ！",id:"Bu-bukan gitu! Kebetulan aja aku ingat!",expr:"kaget",fx:"shake-soft",goto:"s5",voice:"eh"},
 {label:"s5",jp:"気づいたら、窓の外の雨は弱くなっていた。",id:"Tanpa sadar, hujan di luar jendela sudah melemah.",expr:"lembut"},
 {name:"由比ヶ浜さん",jp:"あ、止んできた。じゃあ、私はそろそろ帰るね。",id:"Ah, mulai reda. Kalau gitu aku pulang duluan ya.",expr:"lembut",voice:"mata-ne"},
 {jp:"彼女はバッグを持って立ち上がり、椅子をそっと戻した。",id:"Dia mengambil tasnya, berdiri, lalu mengembalikan kursinya pelan-pelan.",expr:"lembut"},
 {name:"由比ヶ浜さん",jp:"今日はありがとう。隣に座らせてくれて。",id:"Makasih buat hari ini. Sudah bolehin aku duduk di sebelahmu.",expr:"cheerful",voice:"arigatou"},
 {jp:"お礼を言うのは、こっちのほうなのに。",id:"Padahal yang harusnya bilang makasih itu aku."},
 {jp:"一人でいるのは得意なはずだった。……はず、だったんだけどな。",id:"Harusnya aku jago sendirian. …harusnya sih."},
 {name:"由比ヶ浜さん",jp:"じゃあね、比企谷くん。気をつけて帰ってね。",id:"Sampai jumpa ya, Hikigaya-kun. Hati-hati di jalan pulang.",expr:"melambai",voice:"mata-ne"},
 {jp:"ドアのベルが鳴った。帰り際、彼女はドアの前で一度だけ振り返って言った。",id:"Bel pintu berbunyi. Saat pamit, di depan pintu dia menoleh sekali saja dan berkata.",hideSprite:true,bg:"kafeLuar",amb:"hujan"},
 {jp:"彼女は、いたずらっぽく笑った。",id:"Dia tersenyum jahil.",expr:"lembut"},
 {name:"由比ヶ浜さん",jp:"……ねえ、比企谷くん。",id:"…hei, Hikigaya-kun.",expr:"lembut",voice:"nee-hikigaya"},
 {name:"由比ヶ浜さん",jp:"明日も雨らしいよ。",id:"Besok katanya hujan lagi loh.",expr:"teasing",voice:"ashita"},
 {jp:"それだけ言って、今度こそ行ってしまった。",id:"Cuma bilang itu, lalu benar-benar pergi.",hideSprite:true},
 {jp:"空になったカップと、まだ少し温かい隣の席。",id:"Cangkir yang sudah kosong, dan kursi sebelah yang masih sedikit hangat."},
 {jp:"店を出る理由はあった。でも、足がすぐには動かなかった。",id:"Sudah nggak ada alasan buat tetap di kafe. Tapi kakiku nggak langsung bergerak."},
 {jp:"隣の席の温かさだけが、まだそこに残っていた。",id:"Hanya kehangatan kursi sebelah yang masih tertinggal di sana.",hideSprite:true},
 {bg:"kamar",amb:"hujan",bgm:"piano",jp:"その夜、家に帰っても、彼女の言葉が頭から離れなかった。",id:"Malam itu, sesampainya di rumah, kata-katanya nggak mau pergi dari kepalaku.",hideSprite:true},
 {quote:true,jp:"「明日も雨らしいよ」――天気の話か、誘いか。",id:"“Besok katanya hujan lagi” — omongan cuaca, atau undangan?",hideSprite:true},
 {jp:"ベッドに入っても、眠れなかった。明日、あのカフェに行く理由を探していた。",id:"Sudah masuk kasur pun nggak bisa tidur. Aku mencari alasan buat datang ke kafe itu besok.",hideSprite:true},
 {jp:"昔の俺なら、こんな気持ちを笑ってごまかしただろう。今はもう、笑えない。",id:"Dulu aku pasti menertawakan perasaan kayak gini biar bisa menghindar. Sekarang sudah nggak bisa.",hideSprite:true},
 {eyecatch:"翌日",eyecatchId:"Keesokan Harinya",bg:"jalanHujanDeras",amb:"hujan",bgm:"rainy",jp:"翌日の夕方。本当に、雨だった。",id:"Sore hari berikutnya. Hujan beneran turun.",hideSprite:true},
 {jp:"仕事を終えて、私はまっすぐあのカフェへ向かった。",id:"Selesai kerja, aku langsung menuju kafe itu.",hideSprite:true},
 {jp:"いや、雨のせいだけじゃない。足は、まっすぐ同じカフェへ向かっていた。",id:"Bukan, ini bukan cuma karena hujan. Langkahku memang menuju kafe yang sama."},
 {jp:"ドアを押すとベルが鳴った。窓際の席で、彼女はもう座っていた。",id:"Kudorong pintu, bel berbunyi. Di kursi dekat jendela, dia sudah duduk.",expr:"cheerful",bg:"kafeHujan"},
 {jp:"隣の席に、小さな紙袋。",id:"Di kursi sebelahnya, ada kantong kertas kecil."},
 {name:"由比ヶ浜さん",jp:"あら、比企谷くん。今日も来たの？",id:"Ara, Hikigaya-kun. Hari ini datang lagi?",expr:"teasing",voice:"ara-hikigaya"},
 {choice:[
   {jp:"「席、取っててくれたんですか」",id:"“Kursinya dibooking buat aku ya?”",fx:{love:1,trust:1},goto:"d1a"},
   {jp:"「たまたまです」",id:"“Kebetulan aja.”",fx:{open:-1},goto:"d1b"},
   {jp:"「会いたくて来ました」",id:"“Aku datang karena pengin ketemu.”",fx:{love:1,force:1},goto:"d1c"}]},
 {label:"d1a",name:"由比ヶ浜さん",jp:"ふふ、ばれた？　ここ、比企谷くんの席だもん。",id:"Hehe, ketahuan ya? Soalnya ini kursi Hikigaya-kun.",expr:"malu",voice:"fufu",goto:"d2"},
 {label:"d1b",name:"由比ヶ浜さん",jp:"ふーん、たまたまね。……じゃあ、たまたま座って？",id:"Hmm, kebetulan ya. …kalau gitu, kebetulan duduk juga dong?",expr:"teasing-grin",goto:"d2"},
 {label:"d1c",name:"由比ヶ浜さん",jp:"もう、そういうのは心臓に悪いのよ？　……座って、座って。",id:"Aduh, omongan kayak gitu nggak baik buat jantung loh? …duduk, duduk.",expr:"kaget",fx:"shake-soft",goto:"d2",voice:"eh"},
 {label:"d2",jp:"紙袋の中は、まだ温かいクッキーだった。",id:"Isi kantong kertasnya kue kering yang masih hangat.",expr:"lembut"},
 {name:"由比ヶ浜さん",jp:"作りすぎちゃって。よかったら、食べて？",id:"Aku bikin kebanyakan. Kalau mau, makan ya?",expr:"lembut"},
 {jp:"作りすぎた、という割に、きれいに袋詰めされていた。",id:"Katanya kebanyakan, tapi dikemas rapi banget begini."},
 {jp:"袋の口は、丁寧に折られていた。",id:"Mulut kantongnya dilipat dengan rapi."},
 {jp:"誰かのために作ったものは、隠しても分かる。",id:"Sesuatu yang dibuat untuk seseorang tetap ketahuan meski disembunyikan."},
 {quote:true,jp:"「作りすぎた」は、たぶん嘘だ。でも、ありがたく騙されておく。",id:"“Kebanyakan bikin” itu mungkin bohong. Tapi biar saja aku tertipu dengan senang hati."},
 {choice:[
   {jp:"「いただきます。……おいしい」",id:"“Itadakimasu. …enak.”",fx:{love:1,open:1},goto:"d3a"},
   {jp:"「甘いものは、あまり……」",id:"“Aku nggak terlalu suka manis…”",fx:{love:-1},goto:"d3b"},
   {jp:"「毎日焼いてくださいよ」",id:"“Bikinin tiap hari dong.”",fx:{trust:-1,force:1},goto:"d3c"}]},
 {label:"d3a",name:"由比ヶ浜さん",jp:"うふふ。甘さ、控えめにしたの。比企谷くん用に。",id:"Ufufu. Manisnya aku kurangi. Khusus buat Hikigaya-kun.",expr:"malu",voice:"ufufu",fx:"heartbeat",goto:"d4"},
 {label:"d3b",name:"由比ヶ浜さん",jp:"……そっか。じゃあ、無理しないでね。",id:"…gitu ya. Kalau gitu jangan dipaksakan ya.",expr:"sedih",fx:"cold",goto:"d4",voice:"muri-shinaide"},
 {label:"d3c",name:"由比ヶ浜さん",jp:"あらあら、欲張りさんね。……考えておく。",id:"Ara ara, serakah ya. …aku pikirkan dulu.",expr:"ara-ara",voice:"ara-ara",goto:"d4"},
 {label:"d4",jp:"それから一週間。雨の日も、晴れの日も、隣の席は空けてくれていた。",id:"Seminggu setelah itu. Hari hujan maupun cerah, kursi sebelah selalu kosong untukku.",expr:"tertawa"},
 {jp:"クッキーの日も、プリンの日もあった。",id:"Ada hari kue kering, ada hari puding.",expr:"lembut"},
 {jp:"気づけば、家に帰ることより、この席に来ることを考えるようになっていた。",id:"Tanpa sadar, aku jadi lebih memikirkan datang ke kursi ini daripada pulang ke rumah."},
 {name:"由比ヶ浜さん",jp:"ねえ、比企谷くん。仕事、辞めたいって思うことある？　……顔に書いてあるよ。",id:"Hei, Hikigaya-kun. Pernah kepikiran pengin berhenti kerja? …kelihatan di wajahmu loh.",expr:"khawatir",voice:"nee-hikigaya"},
 {choice:[
   {jp:"「毎日ですよ。……でも、ここがあるから」",id:"“Tiap hari. …tapi karena ada tempat ini.”",fx:{love:1,open:2,trust:1},goto:"d5a"},
   {jp:"「ないです。慣れてますから」",id:"“Nggak. Udah biasa kok.”",fx:{open:-1},goto:"d5b"},
   {jp:"「辞めたら、養ってくれますか」",id:"“Kalau berhenti, mau menafkahi aku?”",fx:{force:1,trust:-1},goto:"d5c"}]},
 {label:"d5a",name:"由比ヶ浜さん",jp:"……そっか。じゃあ、この席、ずっと空けておくのよ。",id:"…gitu ya. Kalau gitu, kursi ini akan selalu kukosongkan untukmu.",expr:"lembut",fx:"warm",goto:"d6",voice:"un"},
 {label:"d5b",name:"由比ヶ浜さん",jp:"ふーん。「慣れてる」って、また言った。",id:"Hmm. Bilang “udah biasa” lagi.",expr:"teasing",goto:"d6"},
 {label:"d5c",name:"由比ヶ浜さん",jp:"もう、比企谷くんは。……冗談でも、ドキッとするのよ？",id:"Kamu ini ya, Hikigaya-kun. …meski bercanda, bikin deg-degan loh?",expr:"malu",voice:"mou",goto:"d6"},
 {label:"d6",jp:"店を出る頃には、夕方の空がすっかり暗くなっていた。",id:"Saat keluar dari kafe, langit sore sudah gelap sepenuhnya.",expr:"lembut"},
 {name:"由比ヶ浜さん",jp:"あら、雨、強くなってきたのよ。",id:"Ara, hujannya makin deras ya.",expr:"khawatir",voice:"ara"},
 {jp:"彼女は傘を一度開いて、空を見上げた。",id:"Dia membuka payung sekali dan menengadah ke langit."},
 {jp:"帰るだけのはずが、少しだけ名残惜しかった。",id:"Seharusnya cuma pulang, tapi rasanya sedikit berat."},
 {bg:"jalanHujanDeras",amb:"hujan",bgm:"rainy",jp:"帰り道、雨は本降りになっていた。彼女の傘は、一つだけ。",id:"Di jalan pulang, hujan makin deras. Payungnya cuma satu.",expr:"lembut"},
 {name:"由比ヶ浜さん",jp:"駅まで、傘に一緒に入る？　肩、濡れちゃうけど。",id:"Sampai stasiun, masuk bareng? Bahumu bakal basah sih.",expr:"lembut"},
 {jp:"傘の中で、彼女の肩が少しだけ触れた。",id:"Di dalam payung, bahunya menyentuhku sedikit saja.",cg:"sepayung",hideSprite:true},
 {name:"由比ヶ浜さん",jp:"……ねえ。明日も、来る？",id:"…hei. Besok juga datang?",expr:"ara-ara",voice:"nee"},
 {jp:"雨の音が、答えを急かしていた。",id:"Suara hujan seperti mendesak jawaban.",hideSprite:true},
 {jp:"私は傘の柄を持つ彼女の手を見て、頷いた。",id:"Aku melihat tangannya yang memegang gagang payung, lalu mengangguk.",expr:"lembut"},
 {jp:"「明日も、来ます」",id:"“Besok aku datang lagi.”"},
 {name:"由比ヶ浜さん",jp:"うふふ、約束ね。じゃあ、駅まで送るよ。",id:"Ufufu, janji ya. Kalau gitu, kuantar sampai stasiun.",expr:"cheerful",voice:"ufufu"},
 {jp:"改札の前で彼女は傘を閉じ、濡れた袖を軽く払った。",id:"Di depan gerbang tiket dia menutup payung dan mengibaskan lengan bajunya yang basah.",expr:"lembut",bg:"stasiunHujan"},
 {name:"由比ヶ浜さん",jp:"今日はありがとう。気をつけて帰ってね。",id:"Makasih buat hari ini. Hati-hati pulangnya ya.",expr:"melambai",voice:"arigatou"},
 {jp:"改札の外で手を振る彼女を見て、少しだけ歩く速度が落ちた。",id:"Melihat dia melambai di luar gerbang tiket, langkahku sedikit melambat."},
 {jp:"送られる側になるなんて、思わなかった。",id:"Nggak kusangka aku akan jadi orang yang diantar pulang."},
 {jp:"電車の窓に映る自分の顔は、少しだけ緩んでいた。家に着くまで、その理由を考えなかった。",id:"Wajahku di jendela kereta terlihat sedikit lebih rileks. Sampai rumah, aku nggak memikirkan alasannya.",hideSprite:true},
 {eyecatch:"翌日",eyecatchId:"Keesokan Harinya",bg:"kafeLuar",amb:"hujan",bgm:"rainy",jp:"翌日の夕方、約束どおりカフェへ向かった。",id:"Sore hari berikutnya, aku menuju kafe sesuai janji.",hideSprite:true},
 {jp:"傘を忘れなかった。約束も、忘れていなかった。",id:"Payung nggak kulupakan. Janjinya juga nggak kulupakan.",hideSprite:true},
 {jp:"なのに、店の明かりは消えていた。",id:"Padahal begitu, lampu kafe mati.",hideSprite:true},
 {eyecatch:"第二章　約束",eyecatchId:"Chapter 2 — Janji",jp:"店内は真っ暗で、人の気配もなかった。",id:"Di dalam gelap gulita, nggak ada tanda-tanda orang.",hideSprite:true},
 {jp:"ドアには改装工事のお知らせ。一週間の休業と書いてあった。",id:"Di pintu ada pengumuman renovasi. Tertulis tutup selama satu minggu.",cg:"renovasi",hideSprite:true},
 {jp:"窓の向こうで、椅子が机の上に積まれていた。いつもの席にも、隣の席にも誰もいなかった。",id:"Di balik jendela, kursi-kursi ditumpuk di atas meja. Kursi langgananku dan kursi sebelah sama-sama kosong.",hideSprite:true},
 {jp:"約束は、店が開いていることが前提だった。そう気づいたら、帰る足取りが急に重くなった。",id:"Janji itu ternyata cuma berlaku selama kafenya buka. Begitu sadar, langkah pulangku terasa berat.",hideSprite:true},
 {jp:"連絡先も知らない。待つしかないのかと思った。",id:"Aku bahkan nggak punya kontaknya. Kukira nggak ada yang bisa kulakukan selain menunggu.",hideSprite:true},
 {jp:"そのとき、買い物袋の音が後ろで聞こえた。",id:"Saat itu terdengar suara kantong belanja di belakangku.",hideSprite:true},
 {name:"由比ヶ浜さん",jp:"あら、比企谷くん。やっぱり来たんだ。",id:"Ara, Hikigaya-kun. Ternyata datang juga.",expr:"cheerful",bg:"kafeLuar",voice:"ara-hikigaya"},
 {jp:"振り返ると、店の外で彼女が買い物袋を両手に下げて立っていた。",id:"Saat menoleh, di luar kafe dia berdiri sambil membawa kantong belanja di kedua tangan.",expr:"lembut"},
 {name:"由比ヶ浜さん",jp:"ごめんね、店の貼り紙でさっき知ったの。連絡先、交換してなかったから。",id:"Maaf ya, aku juga baru tahu dari pengumuman di pintu. Kita belum tukar kontak sih.",expr:"khawatir",voice:"gomenne"},
 {jp:"彼女は買い物袋を持ち直し、少しだけ言いにくそうに笑った。",id:"Dia membetulkan pegangan kantong belanjanya dan tersenyum agak sungkan.",expr:"malu"},
 {name:"由比ヶ浜さん",jp:"あらあら、今週の土曜日、うちで夕ごはん食べない？　カフェの代わりに。",id:"Ara ara, Sabtu ini makan malam di rumahku mau? Sebagai ganti kafe.",expr:"malu",voice:"ara-ara"},
 {jp:"土曜日まで三日ある。考える時間は十分だったのに、答えはすぐ口から出そうになった。",id:"Masih tiga hari sampai Sabtu. Waktu berpikir cukup, tapi jawabanku hampir keluar lebih dulu.",expr:"kaget"},
 {choice:[
   {jp:"「ありがとうございます。土曜日の夕方、伺います」",id:"“Terima kasih. Sabtu sore aku datang.”",fx:{love:1,trust:1},goto:"e1a"},
   {jp:"「正直、家で誰かと食べるの、久しぶりで」",id:"“Jujur, makan di rumah bareng seseorang itu sudah lama banget.”",fx:{love:1,open:2},goto:"e1b"},
   {jp:"「土曜日まで待てません。明日も行っていいですか」",id:"“Nggak bisa nunggu Sabtu. Besok juga boleh datang?”",fx:{force:1,trust:-1},goto:"e1c"}]},
 {label:"e1a",name:"由比ヶ浜さん",jp:"うふふ、楽しみにしてる。連絡先、交換しよ。住所、あとで送るね。",id:"Ufufu, kutunggu ya. Tukar kontak yuk? Alamatnya nanti kukirim.",expr:"cheerful",voice:"ufufu",goto:"e2"},
 {label:"e1b",name:"由比ヶ浜さん",jp:"そっか。じゃあ、無理に話さなくていいよ。ごはんを食べに来るだけで。",id:"Begitu ya. Kalau gitu nggak usah memaksakan ngobrol. Datang buat makan saja.",expr:"lembut",goto:"e2",voice:"ii-yo"},
 {label:"e1c",name:"由比ヶ浜さん",jp:"もう、比企谷くんは。……土曜日まで、待っててね？",id:"Kamu ini ya, Hikigaya-kun. …tunggu sampai Sabtu ya?",expr:"malu",voice:"mou",goto:"e2"},
 {label:"e2",jp:"彼女がスマホを出して、その場で連絡先を交換した。住所も送られてきた。彼女の名前が画面に増えただけで、帰り道が少し違って見えた。",id:"Dia mengeluarkan HP-nya, lalu kami bertukar kontak di tempat. Alamatnya juga dikirim. Hanya karena namanya bertambah di layar, jalan pulang terasa sedikit berbeda.",hideSprite:true},
 {jp:"画面に新しく増えた彼女の名前を、もう一度だけ見た。",id:"Nama dia yang baru bertambah di layar kulihat sekali lagi."},
 {jp:"土曜日まで三日。その三日が、やけに長く感じた。",id:"Tiga hari sampai Sabtu. Tiga hari itu terasa sangat lama."},
 {name:"由比ヶ浜さん",jp:"じゃあね。土曜日、雨でも来てね？",id:"Sampai jumpa. Sabtu nanti, meski hujan tetap datang ya?",expr:"melambai",voice:"mata-ne"},
 {jp:"彼女は買い物袋を両手に下げたまま、駅とは反対の道へ歩いていった。",id:"Sambil membawa kantong belanja di kedua tangan, dia berjalan ke arah berlawanan dari stasiun.",hideSprite:true},
 {bg:"kamar",amb:"rumahJam",bgm:"piano",jp:"その夜、ベッドの中で何度も寝返りを打った。人の家で夕ごはん。最後はいつだったか、思い出せなかった。",id:"Malam itu di kasur aku bolak-balik gelisah. Makan malam di rumah orang. Terakhir kapan, aku nggak ingat.",hideSprite:true},
 {jp:"プリンを買っていけばいい。礼儀正しく食べて、礼儀正しく帰る。土曜日はそれだけでいいはずだった。",id:"Bawa puding saja. Makan dengan sopan, pulang dengan sopan. Harusnya hari Sabtu cukup begitu saja.",hideSprite:true},
 {eyecatch:"三日後　土曜日",eyecatchId:"Tiga Hari Kemudian — Sabtu",bg:"jalanStasiun",amb:"none",bgm:"cerah",jp:"三日後の土曜日。夕方五時、私は彼女のマンションの前に立っていた。",id:"Sabtu, tiga hari kemudian. Jam lima sore, aku berdiri di depan apartemennya.",hideSprite:true},
 {jp:"手には小さなプリンの箱。手ぶらで行く勇気はなかった。",id:"Di tanganku ada kotak puding kecil. Aku nggak berani datang dengan tangan kosong.",hideSprite:true},
 {jp:"インターホンを押すと、少し間があって、彼女の声がした。",id:"Saat menekan interkom, setelah jeda sebentar terdengar suaranya.",hideSprite:true,sfx:"synth:intercom"},
 {name:"由比ヶ浜さん",jp:"はーい。比企谷くん？　今開けるね。",id:"Iyaa. Hikigaya-kun? Kubuka sekarang ya.",hideSprite:true,voice:"nee-hikigaya"},
 {jp:"オートロックが開く音がした。エレベーターで三階へ上がり、廊下の奥のドアをノックした。",id:"Terdengar bunyi kunci otomatis terbuka. Aku naik lift ke lantai tiga dan mengetuk pintu di ujung koridor.",hideSprite:true},
 {bg:"ruangMakan",amb:"rumahJam",bgm:"apartemen",jp:"ドアが開くと、味噌汁と焼き魚の匂いがした。",id:"Pintu terbuka, tercium bau sup miso dan ikan bakar.",cg:"sambutApron",hideSprite:true},
 {name:"由比ヶ浜さん",jp:"いらっしゃい。あ、プリン？　ありがとう。",id:"Selamat datang. Ah, puding? Makasih ya.",cg:"sambutApron",hideSprite:true,voice:"arigatou"},
 {jp:"彼女は桃色のエプロンを着けていた。カフェで見る姿より、少しだけ近く見えた。",id:"Dia memakai celemek warna peach. Terlihat sedikit lebih dekat daripada saat di kafe.",cg:"sambutApron",hideSprite:true},
 {jp:"……うわ、エプロン姿。反則だろ、こんなの。",id:"…uwah, sosok pakai celemek. Ini curang sih.",cg:"sambutApron",hideSprite:true},
 {jp:"思わず見とれて、言葉が出てこなかった。",id:"Aku tertegun menatapnya, kata-kata nggak keluar.",cg:"sambutApron",hideSprite:true},
 {jp:"こんなふうに綺麗な人に迎えてもらうなんて、私の人生になかった。",id:"Disambut orang secantik ini, seumur hidup belum pernah kualami.",cg:"sambutApron",hideSprite:true},
 {jp:"迎えてくれる人がいるって、こういうことか。",id:"Jadi begini rasanya ada orang yang menyambut pulang.",cg:"sambutApron",hideSprite:true},
 {name:"由比ヶ浜さん",jp:"スリッパ、そこね。手、洗ったらキッチンに来て？",id:"Sandalnya di situ ya. Setelah cuci tangan, datang ke dapur ya?",expr:"celemek-lembut"},
 {jp:"スリッパを履いて洗面所で手を洗い、タオルを元の位置に戻してから台所へ向かった。",id:"Kupakai sandalnya, cuci tangan di wastafel, mengembalikan handuk ke tempatnya, lalu menuju dapur.",hideSprite:true},
 {bg:"dapur",amb:"dapur",bgm:"cerah",jp:"鍋からは味噌汁の湯気が静かに立っていて、まな板の上には小ねぎが残っていた。",id:"Uap sup miso naik pelan dari panci, dan di talenan tersisa daun bawang kecil.",expr:"celemek-lembut"},
 {name:"由比ヶ浜さん",jp:"あと少しでできるよ。比企谷くんは座ってて。",id:"Sebentar lagi jadi. Hikigaya-kun duduk saja.",expr:"celemek-lembut"},
 {choice:[
   {jp:"「小ねぎ、切ります。包丁貸してください」",id:"“Daun bawangnya biar aku potong. Pinjam pisaunya ya.”",fx:{love:1,trust:1},goto:"e3a"},
   {jp:"「座ると寝そうです。立って見てていいですか」",id:"“Kalau duduk aku bisa ketiduran. Boleh berdiri lihat saja?”",fx:{open:2,love:1},goto:"e3b"},
   {jp:"「エプロン姿、かわいいですね」",id:"“Pakai celemek, manis ya.”",fx:{force:1,trust:-1},goto:"e3c"}]},
 {label:"e3a",name:"由比ヶ浜さん",jp:"あらあら、助かる。じゃあ、私は魚を見るね。",id:"Ara ara, terbantu banget. Kalau gitu aku lihat ikannya ya.",expr:"celemek-malu",voice:"ara-ara",goto:"e4"},
 {label:"e3b",name:"由比ヶ浜さん",jp:"あら、いいよ。でも、倒れそうになったら座ってね？",id:"Ara, boleh. Tapi kalau mau tumbang, duduk ya?",expr:"celemek-ara-ara",voice:"ii-yo",goto:"e4"},
 {label:"e3c",name:"由比ヶ浜さん",jp:"もう、急に言わないで。……手、止まっちゃう。",id:"Aduh, jangan tiba-tiba bilang begitu. …tanganku jadi berhenti nih.",expr:"celemek-malu",fx:"shake-soft",goto:"e4",voice:"ehehe"},
 {label:"e4",bg:"dapur",amb:"dapur",bgm:"cerah",jp:"台所では、魚の焼ける音がしていた。",id:"Di dapur, terdengar suara ikan yang sedang dibakar.",expr:"celemek-lembut"},
 {name:"由比ヶ浜さん",jp:"二人で台所に立つの、いいね。",id:"Berdiri di dapur berdua itu enak ya.",expr:"celemek-cheerful"},
 {jp:"狭い台所で、肩が触れない距離を探した。",id:"Di dapur sempit itu, kucari jarak agar bahu kami nggak bersentuhan."},
 {jp:"その距離さえ、少し嬉しかった。",id:"Jarak itu pun membuatku sedikit senang."},
 {jp:"二人分の食器を並べるのは、思ったより簡単だった。",id:"Menata peralatan makan untuk dua orang ternyata lebih mudah dari yang kukira."},
 {bg:"ruangMakan",amb:"rumahJam",bgm:"apartemen",jp:"食卓には焼き魚、味噌汁、ほうれん草のおひたし。それから、少し多めのごはん。",id:"Di meja ada ikan bakar, sup miso, bayam rebus. Dan nasi yang agak banyak.",cg:"makanMalam",hideSprite:true},
 {name:"由比ヶ浜さん",jp:"じゃあ、いただきましょうか。冷めちゃう前に。",id:"Ayo kita makan, sebelum dingin.",expr:"celemek-cheerful"},
 {quote:true,jp:"「いただきます」と言って箸を取った。誰かが作ってくれた夕ごはんは、思ったより温かかった。",id:"Kuucapkan “selamat makan” lalu kuambil sumpit. Makan malam buatan seseorang ternyata lebih hangat dari yang kukira.",expr:"celemek-lembut"},
 {name:"由比ヶ浜さん",jp:"どう？　味、濃くない？",id:"Gimana? Rasanya nggak terlalu kuat?",expr:"celemek-khawatir"},
 {jp:"私は味噌汁をもう一口飲んでから答えた。",id:"Aku minum sup miso sekali lagi sebelum menjawab.",expr:"celemek-lembut"},
 {jp:"「おいしいです。毎日これなら、文句言いません」",id:"“Enak. Kalau tiap hari begini, aku nggak akan mengeluh.”"},
 {name:"由比ヶ浜さん",jp:"毎日は大変かな。……でも、また作るね。",id:"Kalau tiap hari mungkin berat ya. …tapi nanti kubuat lagi.",expr:"celemek-malu",fx:"warm"},
 {jp:"食べ終わる頃、彼女がくすっと笑った。",id:"Menjelang selesai makan, dia tertawa kecil."},
 {name:"由比ヶ浜さん",jp:"あらあら、ほっぺにごはんついてるよ。",id:"Ara, ada nasi nempel di pipimu loh.",cg:"nasiPipi",hideSprite:true,voice:"ara-ara"},
 {jp:"彼女の指が、そっと頬に触れた。",id:"Jarinya menyentuh pipiku pelan.",cg:"nasiPipi",hideSprite:true},
 {name:"由比ヶ浜さん",jp:"はい、取れた。子どもみたい。",id:"Nah, sudah kuambil. Kayak anak kecil saja.",cg:"nasiPipi",hideSprite:true},
 {jp:"……近い。心臓に悪い。",id:"…dekat banget. Nggak baik buat jantung.",cg:"nasiPipi",hideSprite:true},
 {jp:"わ、やばい。今のは不意打ちだ。反則にもほどがある。",id:"Wah bahaya. Itu serangan tiba-tiba yang nggak adil.",cg:"nasiPipi",hideSprite:true},
 {jp:"私の防御は、ごはん粒ひとつで崩れた。",id:"Pertahananku runtuh cuma gara-gara sebutir nasi.",cg:"nasiPipi",hideSprite:true},
 {jp:"こんなの、顔が熱くなるの我慢できないだろ。",id:"Kalau begini, aku nggak bisa nahan wajah maluku.",cg:"nasiPipi",hideSprite:true},
 {jp:"同級生だったあの子の、小さい頃の写真だった。笑い方が、そっくりだった。",id:"Itu foto anak itu waktu kecil, yang dulu teman sekelasku. Cara tertawanya mirip sekali.",expr:"celemek-lembut"},
 {name:"由比ヶ浜さん",jp:"この家、一人だと静かでね。作りすぎるのも、そのせいかも。",id:"Kalau sendirian, rumah ini sepi. Mungkin karena itu aku sering masak kebanyakan.",expr:"celemek-khawatir"},
 {jp:"娘さんは今、町を出て一人暮らしをしているらしい。だからこのマンションには、彼女しかいないのだろう。",id:"Anaknya sekarang katanya tinggal sendiri di luar kota. Makanya di apartemen ini pasti cuma ada dia.",expr:"celemek-khawatir"},
 {jp:"私は湯のみを両手で持った。",id:"Aku memegang cangkir teh dengan dua tangan."},
 {name:"由比ヶ浜さん",jp:"大丈夫、暗い話じゃないよ。今日は、にぎやかで嬉しかった。",id:"Nggak apa-apa, ini bukan cerita sedih. Hari ini ramai, aku senang.",expr:"celemek-lembut",voice:"daijoubu"},
 {jp:"片付けは二人でやった。彼女が洗い、私が拭く。皿の置き場所を、一度間違えた。",id:"Kami beres-beres berdua. Dia mencuci, aku mengelap. Sekali aku salah menaruh piring.",expr:"celemek-tertawa"},
 {name:"由比ヶ浜さん",jp:"はい、次のお皿。……ありがとうね。",id:"Nih, piring berikutnya. …makasih ya.",expr:"celemek-lembut",voice:"arigatou"},
 {jp:"皿を受け取る手が、彼女の手に少しだけ触れた。",id:"Tangan yang menerima piring itu sedikit menyentuh tangannya."},
 {jp:"二人とも、何も言わなかった。",id:"Kami berdua nggak bilang apa-apa."},
 {name:"由比ヶ浜さん",jp:"そこじゃないよ、比企谷くん。こっち、こっち。",id:"Bukan di situ, Hikigaya-kun. Sini, sini.",expr:"celemek-teasing",voice:"kocchi-oide"},
 {jp:"時計は八時を過ぎていた。帰る理由と、帰りたくない理由が同じくらいあった。",id:"Jam sudah lewat pukul delapan. Alasan pulang dan alasan nggak ingin pulang sama banyaknya.",hideSprite:true},
 {jp:"玄関で靴を履いていると、彼女が台所からプリンの箱を持ってきて、少し迷うように見せた。",id:"Saat aku memakai sepatu di pintu masuk, dia membawakan kotak puding dari dapur dan menunjukkannya agak ragu.",expr:"celemek-lembut"},
 {name:"由比ヶ浜さん",jp:"半分は明日の私。半分は、今食べちゃうかも。",id:"Separuh buat aku besok. Separuh lagi mungkin kumakan sekarang.",expr:"celemek-teasing",voice:"ehehe"},
 {choice:[
   {jp:"「来週、カフェが開いたら、プリンの感想を隣で聞かせてください」",id:"“Minggu depan kalau kafe sudah buka, ceritakan sambil duduk di sebelahku ya.”",fx:{love:1,trust:1},goto:"e5a"},
   {jp:"「今日はごちそうさまでした。帰りたくないくらいです」",id:"“Makasih makanannya hari ini. Sampai rasanya nggak mau pulang.”",fx:{open:2,love:1},goto:"e5b"},
   {jp:"「じゃあ、明日も来ます。合鍵ください」",id:"“Kalau gitu besok aku datang lagi. Minta kunci cadangan dong.”",fx:{force:1,trust:-1},goto:"e5c"}]},
 {label:"e5a",name:"由比ヶ浜さん",jp:"約束ね。隣の席、空けておく。",id:"Janji ya. Kursi sebelah kukosongkan.",expr:"celemek-cheerful",goto:"e6",voice:"vo-yakusoku"},
 {label:"e5b",name:"由比ヶ浜さん",jp:"……そっか。じゃあ、また疲れたら来てね。無理に元気じゃなくていいから。",id:"…begitu ya. Kalau capek lagi, datang ya. Nggak usah memaksakan terlihat baik-baik saja.",expr:"celemek-lembut",fx:"heartbeat",goto:"e6",voice:"muri-shinaide"},
 {label:"e5c",name:"由比ヶ浜さん",jp:"もう、合鍵はまだ早いよ。……来週、カフェでね。",id:"Aduh, kunci cadangan masih terlalu cepat. …minggu depan di kafe ya.",expr:"celemek-malu",goto:"e6",voice:"mou"},
 {label:"e6",name:"由比ヶ浜さん",jp:"じゃあね、比企谷くん。気をつけて帰ってね。",id:"Sampai jumpa, Hikigaya-kun. Hati-hati pulangnya ya.",expr:"celemek-melambai",voice:"mata-ne"},
 {jp:"ドアが閉まる音を聞いてから、エレベーターのボタンを押した。",id:"Setelah mendengar pintu tertutup, aku menekan tombol lift.",hideSprite:true},
 {jp:"外では小雨が上がっていた。傘を持ってこなかったのに、濡れずに帰れそうだった。",id:"Di luar, hujan gerimis sudah reda. Padahal aku nggak bawa payung, sepertinya bisa pulang tanpa basah.",bg:"jalanStasiun",amb:"jangkrik",bgm:"rainy",hideSprite:true},
 {eyecatch:"四日後",eyecatchId:"Empat Hari Kemudian — Kafe Buka Lagi",bg:"kafeHujan",amb:"hujan",bgm:"rainy",jp:"四日後、改装が終わり、カフェの明かりが戻っていた。",id:"Empat hari kemudian, renovasi selesai dan lampu kafe menyala lagi.",hideSprite:true},
 {jp:"ドアを開けると、窓際の席に彼女がいた。隣の席は、空いていた。",id:"Saat membuka pintu, dia ada di kursi dekat jendela. Kursi sebelah kosong.",expr:"lembut"},
 {name:"由比ヶ浜さん",jp:"あら、比企谷くん。来てくれたんだ。",id:"Ara, Hikigaya-kun. Kamu datang juga.",expr:"ara-ara",voice:"ara-hikigaya"},
 {jp:"私は隣の席に座った。その日から、二人の距離は少し変わった。",id:"Aku duduk di kursi sebelah. Sejak hari itu, jarak kami sedikit berubah.",expr:"lembut"},
 {name:"由比ヶ浜さん",jp:"うふふ、やっぱり隣だね。",id:"Ufufu, tetap di sebelah ya.",expr:"lembut",voice:"ufufu"},
 {jp:"一週間ぶりのほうじ茶は、少しだけ温かく感じた。",id:"Hojicha setelah seminggu terasa sedikit lebih hangat."},
 {jp:"店が閉まっていた日々も、無駄じゃなかった気がした。",id:"Hari-hari saat kafe tutup pun terasa nggak sia-sia."},
 {name:"由比ヶ浜さん",jp:"ねえ、これからも隣、空けておくからなのよ。",id:"Hei, mulai sekarang kursi sebelah tetap kukosongkan ya.",expr:"cheerful",voice:"tonari"},
 {jp:"その約束が、帰り道を少し軽くした。",id:"Janji itu membuat jalan pulang sedikit lebih ringan.",hideSprite:true},
 {routeDecision:true},
 {label:"routeRomance",bgm:"pengakuan",eyecatch:"数日後　隣から、隣へ",eyecatchId:"Beberapa Hari Kemudian — Rute Romance",jp:"数日後の夕方、カフェで彼女は少しだけ身を寄せて、メニューを二人で見る距離になった。",id:"Sore beberapa hari kemudian di kafe, dia bergeser sedikit mendekat, sampai jarak kami cukup untuk melihat menu berdua.",hideSprite:true,bg:"kafeHujan",amb:"hujan"},
 {name:"由比ヶ浜さん",jp:"ねえ、比企谷くん。今日は私が奢る。理由は、まだ秘密。",id:"Hei, hari ini aku yang traktir. Alasannya masih rahasia.",expr:"teasing",voice:"nee-hikigaya"},
 {jp:"理由を聞く前に、笑って頷いてしまった。",id:"Sebelum mendengar alasannya, aku sudah tersenyum dan mengangguk.",expr:"tertawa"},
 {name:"由比ヶ浜さん",jp:"理由はね、改装が終わったお祝い。隣に座ってくれて、ありがとう。",id:"Alasannya, merayakan selesainya renovasi. Makasih sudah duduk di sebelahku.",expr:"malu",voice:"arigatou"},
 {jp:"そのとき、スマホが震えた。画面は彼女からも見えたらしい。同僚の女性から、仕事の連絡だった。",id:"Saat itu HP-ku bergetar. Layarnya sepertinya terlihat olehnya juga. Pesan kerja dari rekan perempuan.",expr:"lembut"},
 {name:"由比ヶ浜さん",jp:"……ふーん。その人、よく連絡してくるの？",id:"…hmm. Orang itu sering menghubungimu ya?",expr:"teasing"},
 {jp:"彼女はカップを両手で持ち、視線だけをこちらへ向けた。",id:"Dia memegang cangkir dengan dua tangan, hanya pandangannya yang mengarah padaku.",cg:"jealousy",hideSprite:true},
 {jp:"笑っているのに、目は少しだけ真剣だった。",id:"Dia tersenyum, tapi matanya sedikit serius."},
 {jp:"ごまかしたら、きっと傷つける。そう思った。",id:"Kalau kututupi dengan bercanda, pasti dia terluka. Begitu pikirku."},
 {choice:[
   {jp:"「仕事の連絡です。心配しないでください」",id:"“Cuma urusan kerja. Nggak usah khawatir.”",fx:{love:1,trust:1},goto:"r1a"},
   {jp:"「嫉妬してます？　かわいいですね」",id:"“Cemburu ya? Lucu deh.”",fx:{love:1,force:1},goto:"r1b"},
   {jp:"「まあ、色々ありますよ」",id:"“Ya, macam-macam lah.”",fx:{love:-1,trust:-1},goto:"r1c"}]},
 {label:"r1a",name:"由比ヶ浜さん",jp:"……そっか。ごめんね、変なこと聞いて。",id:"…begitu ya. Maaf ya, nanya yang aneh-aneh.",expr:"malu",goto:"r2",voice:"gomenne"},
 {label:"r1b",name:"由比ヶ浜さん",jp:"ち、違うよ！　……ちょっとだけ、気になっただけ。",id:"Bu-bukan! …cuma sedikit penasaran saja.",expr:"kaget",fx:"shake-soft",goto:"r2",voice:"eh"},
 {label:"r1c",name:"由比ヶ浜さん",jp:"……ふーん。色々、ね。",id:"…hmm. Macam-macam, ya.",expr:"sedih",fx:"cold",goto:"r2"},
 {label:"r2",name:"由比ヶ浜さん",jp:"私ね、誰かにとって一番じゃなくなるのが、少し怖いの。",id:"Aku ini agak takut kalau nggak lagi jadi orang terpenting bagi seseorang.",expr:"sedih",voice:"vo-ichiban"},
 {jp:"言葉を選ぶ前に、心臓が先に反応した。",id:"Sebelum memilih kata, jantungku bereaksi lebih dulu."},
 {jp:"「…………少なくとも、私にとっては一番です」",id:"“…setidaknya, bagiku kamu yang terpenting.”"},
 {name:"由比ヶ浜さん",jp:"……ふふ。そういうこと、急に言うんだから。",id:"…hehe. Kamu ini, tiba-tiba bilang begitu.",expr:"malu",voice:"fufu"},
 {jp:"彼女はすぐに笑って、話を変えた。でも、その言葉は残った。",id:"Dia segera tersenyum dan mengganti topik. Tapi kata-kata itu tertinggal.",expr:"lembut"},
 {name:"由比ヶ浜さん",jp:"あらあら、今度の休み、デパートに行かない？　夏の服を見たいの。",id:"Ara ara, libur berikutnya pergi ke department store yuk? Aku mau lihat baju musim panas.",expr:"cheerful",voice:"ara-ara"},
 {quote:true,jp:"「デートですか」と聞く勇気はなかった。代わりに頷いた。",id:"Aku nggak berani bertanya “ini kencan ya?”. Sebagai gantinya aku mengangguk.",expr:"malu"},
 {name:"由比ヶ浜さん",jp:"じゃあ、土曜日の十一時。駅の改札でね。",id:"Kalau begitu Sabtu jam sebelas. Di gerbang tiket stasiun ya.",expr:"melambai"},
 {jp:"ドアのベルが鳴って、彼女は先に店を出た。土曜日が少し近くなった気がした。",id:"Bel pintu berdenting, dia keluar kafe lebih dulu. Hari Sabtu terasa sedikit lebih dekat.",hideSprite:true},
 {eyecatch:"土曜日",eyecatchId:"Hari Sabtu — Kencan Department Store",bg:"stasiunSiang",amb:"kereta",bgm:"cerah",jp:"土曜日の十一時。改札の前で、彼女は手を振っていた。",id:"Sabtu jam sebelas. Di depan gerbang tiket, dia melambai ke arahku.",cg:"kencanGerbang",hideSprite:true},
 {jp:"いつものセーターじゃない。淡い色のワンピースだった。",id:"Bukan sweater biasanya. Dia memakai gaun warna lembut.",cg:"kencanGerbang",hideSprite:true},
 {name:"由比ヶ浜さん",jp:"待った？　……どうかな、この服。",id:"Nunggu lama? …gimana, baju ini?",expr:"date-malu",voice:"eh"},
 {choice:[
   {jp:"「似合ってます。今日、一段と」",id:"“Cocok banget. Hari ini kamu jauh lebih cantik.”",fx:{love:1,trust:1},goto:"r3a"},
   {jp:"「いつもと違うので、びっくりしました」",id:"“Beda dari biasanya, aku kaget.”",fx:{love:1,open:1},goto:"r3b"},
   {jp:"「デートみたいですね」",id:"“Kayak kencan ya.”",fx:{force:1},goto:"r3c"}]},
 {label:"r3a",name:"由比ヶ浜さん",jp:"えへへ。……じゃあ、今日はこの服でよかった。",id:"Ehehe. …kalau begitu, hari ini pakai baju ini sudah tepat.",expr:"date-malu",voice:"ehehe",fx:"heartbeat",goto:"r4"},
 {label:"r3b",name:"由比ヶ浜さん",jp:"ふふ、成功かな。たまには、ね。",id:"Hehe, berhasil ya. Sesekali boleh kan.",expr:"date-teasing",voice:"fufu",goto:"r4"},
 {label:"r3c",name:"由比ヶ浜さん",jp:"もう、そういうのは……。……否定は、しないけど。",id:"Aduh, omongan begitu… …aku nggak menyangkal sih.",expr:"date-malu",goto:"r4",voice:"mou"},
 {label:"r4",bg:"deptStore",amb:"deptStoreAmb",bgm:"cerah",cg:"deptStore",jp:"デパートの中は明るくて、外の光が窓から差し込んでいた。",id:"Di dalam department store terang, cahaya dari luar masuk melalui jendela.",hideSprite:true},
 {jp:"彼女は店内を見回して、嬉しそうに息を弾ませた。",id:"Dia melihat sekeliling toko dengan bersemangat."},
 {name:"由比ヶ浜さん",jp:"ねえ、今日はゆっくり見ようね。急がないで。",id:"Hei, hari ini lihat pelan-pelan ya. Nggak usah buru-buru.",expr:"date-cheerful",voice:"nee"},
 {jp:"急がない一日なんて、いつぶりだろう。",id:"Sudah berapa lama ya, aku nggak punya hari yang santai begini."},
 {jp:"彼女は淡い色の口紅を試して、小さく頷いた。それから夏のワンピースを二着手に取り、鏡の前で首をかしげた。",id:"Dia mencoba lipstik warna lembut dan mengangguk kecil. Lalu memegang dua gaun musim panas dan memiringkan kepala di depan cermin.",expr:"date-lembut"},
 {name:"由比ヶ浜さん",jp:"ねえ、どっちがいいと思う？　白いのと、淡い桃色の。",id:"Hei, menurutmu mana yang bagus? Yang putih atau peach lembut?",expr:"date-cheerful",voice:"nee-nee"},
 {choice:[
   {jp:"「桃色。髪の色に合います」",id:"“Yang peach. Cocok dengan warna rambutmu.”",fx:{love:1,trust:1},goto:"r5a"},
   {jp:"「白いほう。海に似合いそうです」",id:"“Yang putih. Kelihatannya cocok buat ke pantai.”",fx:{love:1},goto:"r5b"},
   {jp:"「両方買えばいいじゃないですか」",id:"“Beli dua-duanya saja.”",fx:{force:1},goto:"r5c"}]},
 {label:"r5a",name:"由比ヶ浜さん",jp:"あら、桃色を選んでくれて嬉しい。……でも、今日は白い一着だけ買うね。海にも着ていけそうだし。次は桃色、約束ね。",id:"Ara, senang kamu pilihkan yang peach. …tapi hari ini beli satu yang putih saja ya, kelihatannya bisa dipakai ke pantai juga. Lain kali yang peach, janji ya.",expr:"date-malu",voice:"ara-ara",goto:"r6"},
 {label:"r5b",name:"由比ヶ浜さん",jp:"海かあ。……じゃあ、白いほう。今度、着ていくのよ。",id:"Pantai ya. …kalau begitu yang putih. Nanti kupakai ya.",expr:"date-cheerful",goto:"r6",voice:"un"},
 {label:"r5c",name:"由比ヶ浜さん",jp:"もう、欲張りはダメ。……白い一着だけ、大事に着るの。海用にね。",id:"Aduh, serakah itu nggak boleh. …satu yang putih saja, kupakai baik-baik. Buat ke pantai ya.",expr:"date-teasing",goto:"r6",voice:"mou"},
 {label:"r6",jp:"会計のあと、彼女は小さな紙袋を私に渡した。いつの間にか買っていたらしい。",id:"Setelah bayar, dia memberikan kantong kertas kecil padaku. Ternyata diam-diam sudah dibelinya.",expr:"date-lembut"},
 {name:"由比ヶ浜さん",jp:"はい、ハンカチ。雨の日に濡れたら、拭けるように。",id:"Nih, saputangan. Biar kalau basah di hari hujan, bisa dipakai mengelap.",expr:"date-malu"},
 {jp:"最初の日、タオルを渡してくれたことを思い出した。",id:"Aku teringat hari pertama, saat dia memberiku handuk.",expr:"date-lembut"},
 {jp:"新しいハンカチなのに、彼女の温かさが残っている気がした。",id:"Meski saputangan baru, rasanya kehangatannya masih tertinggal."},
 {name:"由比ヶ浜さん",jp:"大事にしてね。……約束だよ。",id:"Jaga baik-baik ya. …janji loh.",expr:"date-lembut"},
 {jp:"「ありがとうございます。大事にします」",id:"“Terima kasih. Akan kujaga baik-baik.”"},
 {name:"由比ヶ浜さん",jp:"来月、海に行こうね。白いワンピース、着ていくから。",id:"Bulan depan ke pantai yuk. Gaun putihnya kupakai.",expr:"date-cheerful"},
 {name:"由比ヶ浜さん",jp:"うふふ。じゃあね、比企谷くん。今日は楽しかった。",id:"Ufufu. Sampai jumpa ya, Hikigaya-kun. Hari ini menyenangkan.",expr:"date-cheerful",voice:"ufufu"},
 {amb:"kereta",jp:"駅前で別れて、家へ歩いて帰る彼女の背中を見送ってから、私は改札を抜けた。",id:"Berpisah di depan stasiun, kupandangi dia berjalan pulang, baru aku melewati gerbang tiket.",bg:"stasiunSiang",hideSprite:true},
 {eyecatch:"一か月後　夏",eyecatchId:"Satu Bulan Kemudian — Musim Panas",bg:"stasiunSiang",amb:"kereta",bgm:"pantai",jp:"一か月後、夏。約束どおり、海に近い駅で電車を降りると、潮の匂いがした。",id:"Satu bulan kemudian, musim panas. Sesuai janji, saat turun dari kereta di stasiun dekat pantai, tercium bau laut.",hideSprite:true},
 {jp:"彼女は白いワンピースで、駅前の日陰で麦わら帽子を手に待っていた。約束どおり、海用だった。",id:"Dia memakai gaun putih, menunggu di tempat teduh depan stasiun sambil memegang topi jerami. Sesuai janji, itu gaun buat ke pantai.",expr:"pantai-cheerful",bg:"stasiunSiang"},
 {name:"由比ヶ浜さん",jp:"比企谷くん、海だよ海。……ほら、早く行こ？",id:"Hikigaya-kun, laut loh laut. …ayo, cepat pergi?",expr:"pantai-cheerful",bg:"stasiunSiang"},
 {jp:"砂浜へ下りる坂道で、彼女のサンダルが小さく鳴った。",id:"Di jalan menurun ke pantai berpasir, sandalnya berbunyi kecil.",hideSprite:true,bg:"pantaiBg",amb:"ombak"},
 {name:"由比ヶ浜さん",jp:"ねえ、潮の匂い、するでしょ？",id:"Hei, bau lautnya tercium kan?",expr:"pantai-cheerful",voice:"nee"},
 {jp:"帽子のつばの影で、彼女は眩しそうに目を細めて笑った。",id:"Di bawah bayangan pinggiran topi, dia tersenyum sambil menyipitkan mata karena silau."},
 {jp:"夏が、やっと本物になった気がした。",id:"Musim panas akhirnya terasa nyata."},
 {jp:"波打ち際で、彼女は素足になって笑った。",id:"Di tepi ombak, dia melepas alas kaki dan tertawa.",cg:"pantai",hideSprite:true},
 {name:"由比ヶ浜さん",jp:"冷たい！　……ねえ、比企谷くんも入って？",id:"Dingin! …hei, Hikigaya-kun juga masuk dong?",expr:"pantai-cheerful",voice:"nee-hikigaya"},
 {choice:[
   {jp:"靴を脱いで、隣に立つ",id:"Melepas sepatu dan berdiri di sebelahnya",fx:{love:1,trust:1},goto:"r7a"},
   {jp:"「見てるほうが好きです」",id:"“Aku lebih suka melihat saja.”",fx:{love:1,open:1},goto:"r7b"},
   {jp:"水をかけてみる",id:"Mencoba menyipratkan air",fx:{force:1},goto:"r7c"}]},
 {label:"r7a",name:"由比ヶ浜さん",jp:"えへへ。……隣、やっぱり落ち着くね。",id:"Ehehe. …di sebelahmu memang menenangkan ya.",expr:"pantai-malu",voice:"ehehe",fx:"heartbeat",goto:"r8"},
 {label:"r7b",name:"由比ヶ浜さん",jp:"ふーん。じゃあ、ちゃんと見ててね。",id:"Hmm. Kalau begitu lihat baik-baik ya.",expr:"pantai-teasing",goto:"r8"},
 {label:"r7c",name:"由比ヶ浜さん",jp:"きゃっ！　もう、比企谷くんは！",id:"Kya! Aduh, Hikigaya-kun ini!",expr:"pantai-malu",fx:"shake-soft",voice:"mou",goto:"r8"},
 {label:"r8",amb:"kereta",jp:"夕方、駅で帰りの電車を待つあいだ、彼女は少し眠そうだった。",id:"Sore hari, di stasiun sambil menunggu kereta pulang, dia terlihat agak mengantuk.",expr:"pantai-lembut",bg:"stasiunSenja"},
 {bg:"stasiunSenja",jp:"濡れた裾が、夕日の色に染まっていた。",id:"Ujung bajunya yang basah berwarna cahaya sore."},
 {name:"由比ヶ浜さん",jp:"あら、今日はよく歩いたね。……楽しかった。",id:"Ara, hari ini banyak jalan ya. …menyenangkan.",expr:"pantai-lembut",voice:"ara",bg:"stasiunSenja"},
 {name:"由比ヶ浜さん",jp:"……また来年も、来れるかな。",id:"…tahun depan bisa datang lagi nggak ya.",expr:"pantai-lembut",bg:"stasiunSenja",voice:"mata-ne"},
 {jp:"「来れますよ。来年も隣にいます。約束します」",id:"“Bisa. Tahun depan juga aku di sebelahmu. Janji.”"},
 {name:"由比ヶ浜さん",jp:"約束ね。……じゃあ、帰りの電車、一緒に乗ろ。いつもの駅で、私は歩いて帰るから。",id:"Janji ya. …kalau begitu naik kereta pulang bareng yuk. Di stasiun biasa, aku jalan pulang.",expr:"pantai-cheerful",bg:"stasiunSenja"},
 {jp:"電車の窓の向こうで、夕日がゆっくり沈んでいった。いつもの駅で彼女が降り、私はその背中を見送った。",id:"Di luar jendela kereta, matahari sore perlahan tenggelam. Di stasiun biasa dia turun, dan kupandangi punggungnya sampai jauh.",hideSprite:true},
 {eyecatch:"翌週　夏祭り",eyecatchId:"Minggu Berikutnya — Festival Musim Panas",bg:"festivalBg",amb:"jangkrik",bgm:"cerah",cg:"festival",jp:"翌週の夜、神社の参道に提灯が並んでいた。",id:"Malam minggu berikutnya, lampion berjejer di jalan menuju kuil.",hideSprite:true},
 {jp:"彼女は紺色の浴衣で、桜の柄が提灯の灯りに浮かんでいた。",id:"Dia memakai yukata biru tua, motif sakuranya tampak jelas dalam cahaya lampion.",cg:"festival",hideSprite:true},
 {jp:"……うわ。浴衣姿、反則だろ。",id:"…uwah. Sosok pakai yukata, ini curang sih.",cg:"festival",hideSprite:true},
 {jp:"提灯の明かりの中で、彼女だけが少し違って見えた。",id:"Di cahaya lampion, dia saja yang terlihat sedikit berbeda.",cg:"festival",hideSprite:true},
 {jp:"こんな綺麗な人が隣を歩くなんて、私の人生に無かった。",id:"Orang secantik ini berjalan di sebelahku, nggak pernah ada di hidupku.",cg:"festival",hideSprite:true},
 {name:"由比ヶ浜さん",jp:"……どうかな。浴衣、久しぶりで。",id:"…gimana? Yukata, sudah lama nggak pakai.",expr:"yukata-malu",voice:"un"},
 {choice:[
   {jp:"「似合ってます。目が離せません」",id:"“Cocok. Mataku nggak bisa lepas.”",fx:{love:1,trust:1},goto:"r9a"},
   {jp:"「歩きにくくないですか。ゆっくり行きましょう」",id:"“Nggak susah jalan? Pelan-pelan saja ya.”",fx:{trust:1,open:1},goto:"r9b"},
   {jp:"「写真、撮っていいですか」",id:"“Boleh foto nggak?”",fx:{force:1},goto:"r9c"}]},
 {label:"r9a",name:"由比ヶ浜さん",jp:"もう、そういうこと言うの、上手になったのよ。",id:"Aduh, kamu makin pintar bilang begitu ya.",expr:"yukata-malu",fx:"heartbeat",goto:"r10",voice:"mou-only"},
 {label:"r9b",name:"由比ヶ浜さん",jp:"うふふ、ありがとう。……じゃあ、袖につかまってもいい？",id:"Ufufu, makasih. …kalau begitu boleh pegang lengan bajumu?",expr:"yukata-lembut",voice:"ufufu",goto:"r10"},
 {label:"r9c",name:"由比ヶ浜さん",jp:"えっ、恥ずかしいよ。……一枚だけ、ね。",id:"Eh, malu loh. …satu saja ya.",expr:"yukata-malu",goto:"r10",voice:"eh"},
 {label:"r10",amb:"hanabi",jp:"屋台で焼きそばを買って、花火の音を遠くに聞いた。",id:"Kami membeli yakisoba di stan dan mendengar suara kembang api dari jauh.",expr:"yukata-cheerful"},
 {name:"由比ヶ浜さん",jp:"ねえ、焼きそば、熱いうちに食べよ？",id:"Hei, yakisobanya makan selagi panas yuk?",expr:"yukata-cheerful",voice:"nee-nee"},
 {jp:"提灯の明かりで、彼女の頬が少し赤く見えた。",id:"Cahaya lampion membuat pipinya terlihat sedikit merah."},
 {jp:"祭りの音より、隣の笑い声が近かった。",id:"Suara tawanya di sebelahku terdengar lebih dekat daripada keramaian festival."},
 {name:"由比ヶ浜さん",jp:"はい、あーん。……冗談、冗談。",id:"Nih, aaan. …bercanda, bercanda.",expr:"yukata-malu",voice:"ehehe"},
 {jp:"冗談なのに、顔が熱くなった。提灯のせいにしておく。",id:"Padahal bercanda, wajahku panas. Kusalahkan lampion saja."},
 {jp:"花火が上がるたび、彼女の横顔が色づいた。",id:"Setiap kembang api meledak, cahaya warna-warni menyapu wajahnya dari samping.",cg:"hanabi",hideSprite:true},
 {jp:"彼女は空を見上げて、小さく笑っていた。",id:"Dia menengadah ke langit dan tersenyum kecil.",cg:"hanabi",hideSprite:true},
 {jp:"……ああ、ダメだ。",id:"…ah, gawat.",cg:"hanabi",hideSprite:true},
 {jp:"私はこの人を、本気で好きになり始めている。",id:"Aku mulai benar-benar menyukai orang ini.",cg:"hanabi",hideSprite:true},
 {jp:"最初は、自分の気持ちが分からなかった。",id:"Awalnya aku nggak paham perasaanku sendiri.",cg:"hanabi",hideSprite:true},
 {jp:"優しさに甘えているだけなのかと思った。",id:"Kukira aku cuma sedang manja karena kebaikannya.",cg:"hanabi",hideSprite:true},
 {jp:"でも今、目が離せないのは花火じゃない。",id:"Tapi sekarang, yang nggak bisa kualihkan pandanganku darinya bukan kembang api.",cg:"hanabi",hideSprite:true},
 {jp:"隣で笑う、彼女の顔だった。",id:"Melainkan wajahnya yang tersenyum di sebelahku.",cg:"hanabi",hideSprite:true},
 {name:"由比ヶ浜さん",amb:"jangkrik",jp:"ねえ、来年も一緒に来たいな。……ダメ？",id:"Hei, tahun depan juga pengin datang bareng. …nggak boleh?",expr:"yukata-lembut",voice:"nee"},
 {jp:"「ダメなわけ、ないでしょう」",id:"“Mana mungkin nggak boleh.”"},
 {amb:"kereta",jp:"帰り道、彼女は駅の前で小さく手を振った。",id:"Di jalan pulang, dia melambai kecil di depan stasiun.",expr:"yukata-cheerful",bg:"stasiunSenja"},
 {name:"由比ヶ浜さん",jp:"じゃあね。今日の浴衣、覚えててね。",id:"Sampai jumpa. Yukata hari ini, ingat ya.",expr:"yukata-cheerful",bg:"stasiunSenja",voice:"mata-ne"},
 {jp:"「忘れるわけ、ないですよ」",id:"“Mana mungkin kulupakan.”"},
 {name:"由比ヶ浜さん",bg:"stasiunSenja",jp:"えへへ。……じゃあ、また来年ね。",id:"Ehehe. …kalau begitu, tahun depan lagi ya.",expr:"yukata-malu",voice:"ehehe"},
 {jp:"彼女はマンションへ続く道へ、私は改札へ向かった。",id:"Dia menuju jalan ke apartemennya, aku menuju gerbang tiket.",hideSprite:true},
 {amb:"rumahJam",jp:"家に帰っても、提灯の明かりが目に残っていた。",id:"Sesampainya di rumah, cahaya lampion masih tertinggal di mata.",hideSprite:true,bg:"kamar"},
 {eyecatch:"数日後",eyecatchId:"Beberapa Hari Kemudian",bg:"kafeHujan",amb:"hujan",bgm:"rainy",jp:"数日後の夕方、彼女から短い連絡が来た。",id:"Sore beberapa hari kemudian, datang pesan singkat darinya.",hideSprite:true,sfx:"synth:message"},
 {quote:true,jp:"「ごめんね、今日はカフェ行けない。少し熱っぽくて」",id:"“Maaf ya, hari ini nggak bisa ke kafe. Agak demam.”",hideSprite:true},
 {jp:"私は薬局で解熱剤とスポーツドリンクを買い、彼女のマンションへ向かった。",id:"Aku membeli obat penurun panas dan minuman isotonik di apotek, lalu menuju apartemennya.",hideSprite:true},
 {jp:"インターホンを押すと、弱い声が返ってきた。",id:"Saat menekan interkom, terdengar suara lemah membalas.",hideSprite:true,bg:"jalanStasiun",amb:"none",sfx:"synth:intercom"},
 {name:"由比ヶ浜さん",jp:"……比企谷くん？　どうして。",id:"…Hikigaya-kun? Kenapa datang?",hideSprite:true,bg:"jalanStasiun",voice:"eh"},
 {jp:"ドアが少し開いて、彼女は壁に手をついて立っていた。",id:"Pintu terbuka sedikit, dia berdiri sambil berpegangan pada dinding.",expr:"roomwear-lembut",bg:"ruangSantai"},
 {jp:"顔が赤く、息も少し荒かった。",id:"Wajahnya merah, napasnya sedikit berat.",hideSprite:true},
 {jp:"来てよかった。心から、そう思った。",id:"Syukurlah aku datang. Itu yang benar-benar kupikirkan.",hideSprite:true},
 {name:"由比ヶ浜さん",jp:"ごめんね、こんな姿で。……入って？",id:"Maaf ya, dengan keadaan begini. …masuk?",expr:"roomwear-lembut",voice:"gomenne"},
 {choice:[
   {jp:"「お粥を作ります。今日は座っててください」",id:"“Aku buatkan bubur. Hari ini duduk saja ya.”",fx:{love:1,trust:1},goto:"r11a"},
   {jp:"「心配で。顔だけ見たら帰ります」",id:"“Aku khawatir. Aku cuma mau memastikan keadaanmu, habis itu pulang.”",fx:{trust:1},goto:"r11b"},
   {jp:"「一人にできません。泊まります」",id:"“Nggak bisa kutinggal sendiri. Aku menginap.”",fx:{force:1,trust:-1},goto:"r11c"}]},
 {label:"r11a",name:"由比ヶ浜さん",jp:"……ありがとう。じゃあ、今日は甘えちゃうのよ。",id:"…makasih. Kalau begitu hari ini aku manja ya.",expr:"roomwear-malu",goto:"r12",voice:"arigatou"},
 {label:"r11b",name:"由比ヶ浜さん",jp:"ふふ、顔見たら、帰れなくなるかもよ。",id:"Hehe, kalau sudah lihat wajahku, mungkin nggak bisa pulang loh.",expr:"roomwear-teasing",voice:"fufu",goto:"r11b2"},
 {label:"r11c",name:"由比ヶ浜さん",jp:"もう、泊まるのはダメ。……でも、少しだけいて？",id:"Aduh, menginap nggak boleh. …tapi tinggal sebentar ya?",expr:"roomwear-malu",goto:"r12",voice:"mou-only"},
 {label:"r11b2",jp:"彼女がよろけて壁に手をついた。顔だけ見て帰るなんて、できなかった。",id:"Dia terhuyung dan berpegangan pada dinding. Mana bisa aku pulang cuma setelah melihat wajahnya.",hideSprite:true,goto:"r12"},
 {label:"r12",bg:"ruangSantai",amb:"dapur",bgm:"dirawat",jp:"彼女をソファに座らせ、薬と飲み物を渡してから、私は台所でお粥を作った。",id:"Kududukkan dia di sofa, kuberikan obat dan minuman, lalu kubuatkan bubur di dapur.",expr:"roomwear-lembut",cg:"sakit",hideSprite:true},
 {jp:"エプロンを借りたら、少し小さかった。彼女が小さく笑った。",id:"Saat meminjam celemeknya, ukurannya agak kecil. Dia tertawa kecil.",expr:"roomwear-cheerful"},
 {name:"由比ヶ浜さん",jp:"うふふ、似合ってるよ。……ありがとうね。",id:"Ufufu, cocok loh. …makasih ya.",expr:"roomwear-lembut",voice:"ufufu"},
 {jp:"お粥を半分食べると、彼女は湯のみを両手で持った。",id:"Setelah makan separuh bubur, dia memegang cangkir teh dengan dua tangan.",cg:"sakit",hideSprite:true},
 {name:"由比ヶ浜さん",jp:"あら、温かい。……少し、楽になったよ。",id:"Ara, hangat. …sudah sedikit enakan.",expr:"roomwear-lembut",voice:"ara-ara"},
 {jp:"湯気の向こうで、彼女は安心したように目を細めた。",id:"Di balik uap, dia menyipitkan mata dengan lega."},
 {name:"由比ヶ浜さん",jp:"私ね、誰かの負担になるのが怖くて。だから、いつも大丈夫って言っちゃう。",id:"Aku ini takut jadi beban seseorang. Makanya selalu bilang nggak apa-apa.",expr:"roomwear-lembut",voice:"vo-beban"},
 {jp:"「負担じゃないです。隣にいたいから、来たんです」",id:"“Kamu bukan beban. Karena ingin di sebelahmu, makanya aku datang.”"},
 {name:"由比ヶ浜さん",jp:"……そうなんだ。じゃあ、今日は信じるのよ。",id:"…begitu ya. Kalau begitu hari ini kupercaya.",expr:"roomwear-malu",fx:"warm",voice:"sou-nanda"},
 {jp:"ポケットのハンカチで、彼女の額をそっと拭った。あの日もらったものだった。",id:"Dengan saputangan di sakuku, kuusap keningnya pelan. Itu saputangan yang kuterima hari itu.",hideSprite:true},
 {jp:"熱が少し下がったのを確認して、私は玄関で靴を履いた。",id:"Setelah memastikan demamnya sedikit turun, aku memakai sepatu di pintu masuk.",expr:"roomwear-lembut",bg:"ruangSantai",amb:"rumahJam"},
 {name:"由比ヶ浜さん",jp:"じゃあね。……来てくれて、本当にありがとう。",id:"Sampai jumpa. …makasih banyak sudah datang.",expr:"roomwear-cheerful",voice:"mata-ne"},
 {jp:"ドアが閉まる前に、彼女はもう一度だけ笑った。",id:"Sebelum pintu tertutup, dia tersenyum sekali lagi.",hideSprite:true},
 {eyecatch:"一週間後",eyecatchId:"Satu Minggu Kemudian",bg:"kafeHujan",amb:"hujan",bgm:"pengakuan",jp:"一週間後、雨のカフェ。いつもの席に、彼女がいた。",id:"Satu minggu kemudian, kafe saat hujan. Dia ada di kursi langganan.",expr:"lembut"},
 {name:"由比ヶ浜さん",jp:"あら、比企谷くん。今日も雨宿り？",id:"Ara, Hikigaya-kun. Hari ini juga berteduh?",expr:"teasing",voice:"ara-hikigaya"},
 {jp:"私は隣の席に座った。今日は、言わなければいけないことがあった。",id:"Aku duduk di kursi sebelah. Hari ini ada hal yang harus kukatakan.",expr:"lembut"},
 {jp:"ホットほうじ茶を頼んだ。彼女はいつもの笑顔で、私を見ていた。",id:"Aku pesan hojicha hangat. Dia menatapku dengan senyum biasanya.",expr:"lembut"},
 {jp:"言葉を何度も頭の中で並べ替えた。どれも、少し違う気がした。",id:"Kata-kata kususun ulang berkali-kali di kepala. Semuanya terasa sedikit salah."},
 {name:"由比ヶ浜さん",jp:"あらあら、今日は真剣な顔。……言いたいこと、あるんでしょ？",id:"Ara ara, hari ini wajahmu serius. …ada yang mau kamu bilang, kan?",expr:"teasing",voice:"ara-ara"},
 {jp:"「……少し、話があります」",id:"“…ada yang mau kubicarakan.”"},
 {name:"由比ヶ浜さん",jp:"うん。聞くよ。",id:"Iya. Kudengarkan.",expr:"lembut",voice:"un-un"},
 {jp:"心臓がうるさかった。雨音より、ずっと大きく聞こえた。",id:"Jantungku berisik. Terdengar jauh lebih keras daripada suara hujan."},
 {jp:"彼女は急かさなかった。ただ、隣で待ってくれていた。",id:"Dia nggak mendesak. Cuma menunggu di sebelahku."},
 {jp:"逃げるのは、今日で終わりにする。そう決めて、顔を上げた。",id:"Hari ini aku berhenti menghindar. Dengan tekad itu, kuangkat wajahku."},
 {jp:"カップを置いて、彼女の目を見た。",id:"Kuletakkan cangkir dan menatap matanya."},
 {jp:"彼女の笑顔が、少しだけ止まった。カップを持つ手も、止まった。",id:"Senyumnya berhenti sejenak. Tangan yang memegang cangkir pun ikut berhenti.",expr:"kaget"},
 {name:"由比ヶ浜さん",jp:"……比企谷くん？",id:"…Hikigaya-kun?",expr:"kaget"},
 {jp:"頬が、ほんのり赤かった。逃げ場は、もうなかった。",id:"Pipinya merona tipis. Sudah nggak ada jalan buat kabur."},
 {choice:[
   {jp:"「隣の席じゃなくて、私の隣にずっといてください」",id:"“Bukan cuma duduk di sebelahku — tetaplah di sisiku. Selamanya.”",fx:{love:2,trust:1},goto:"r13a"},
   {jp:"「好きです。対等に、一緒にいたい」",id:"“Aku suka kamu. Aku ingin kita bersama sebagai pasangan yang setara.”",fx:{love:2,open:1},goto:"r13b"},
   {jp:"「もう、離しませんから」",id:"“Aku nggak akan melepaskanmu lagi.”",fx:{force:1},goto:"r13c"}]},
 {label:"r13a",name:"由比ヶ浜さん",jp:"……えっ。",id:"…eh?",expr:"kaget",voice:"eh",fx:"heartbeat"},
 {jp:"彼女は両手で顔を隠して、指の隙間から私を見た。耳まで赤かった。考えているのが、分かった。",id:"Dia menutupi wajah dengan kedua tangan dan melihatku dari sela jari. Telinganya sampai merah. Aku tahu dia sedang berpikir."},
 {name:"由比ヶ浜さん",jp:"……ずっと、だよ？　私、負担にならない？",id:"…selamanya, loh? Aku nggak akan jadi beban?",expr:"malu",voice:"vo-zutto"},
 {jp:"「はい。負担じゃありません。隣にいたいから、言ったんです」",id:"“Iya. Kamu bukan beban. Karena ingin di sebelahmu, makanya kubilang.”"},
 {name:"由比ヶ浜さん",jp:"……うん。じゃあ、私もずっと隣にいる。安心した。",id:"…iya. Kalau begitu aku juga selamanya di sebelahmu. Aku lega.",expr:"malu",voice:"soba-ni-iru",goto:"r14"},
 {label:"r13b",jp:"彼女は目を丸くして、それから照れたように笑った。",id:"Matanya membelalak, lalu dia tersenyum malu-malu.",expr:"kaget",fx:"heartbeat"},
 {name:"由比ヶ浜さん",jp:"対等に、かぁ。……負担に思わなくて、いいの？",id:"Setara ya. …nggak apa-apa kalau aku nggak merasa jadi beban?",expr:"malu"},
 {name:"由比ヶ浜さん",jp:"……うん、私も好きだよ。ずっと前から。",id:"…iya, aku juga suka. Sudah sejak lama.",expr:"malu",voice:"suki"},
 {jp:"胸の奥で、何かがほどけた。雨音が、急に優しく聞こえた。",id:"Di dalam dadaku, sesuatu terlepas. Suara hujan tiba-tiba terdengar lembut.",goto:"r14"},
 {label:"r13c",jp:"彼女は一瞬固まって、耳まで赤くなった。",id:"Dia membeku sesaat, lalu telinganya memerah.",expr:"kaget",fx:"heartbeat"},
 {name:"由比ヶ浜さん",jp:"もう、強引ね。……本当に、私でいいの？",id:"Aduh, memaksa ya. …benar-benar nggak apa-apa denganku?",expr:"malu",voice:"eh"},
 {name:"由比ヶ浜さん",jp:"……でも、離れたくないのは、私も同じ。安心した。",id:"…tapi yang nggak mau berpisah, aku juga sama. Aku lega.",expr:"lembut",goto:"r14",voice:"soba-ni-iru"},
 {label:"r14",jp:"彼女の手が、テーブルの上で私の手に重なった。",id:"Tangannya menumpuk di atas tanganku di meja.",cg:"pengakuan",hideSprite:true},
 {jp:"温かかった。逃げないでいてくれたことが、信じられなかった。",id:"Hangat. Aku nggak percaya dia tetap di sini dan nggak menjauh.",cg:"pengakuan",hideSprite:true},
 {jp:"「……ありがとう、ございます」",id:"“…terima kasih.”",cg:"pengakuan",hideSprite:true},
 {name:"由比ヶ浜さん",jp:"うふふ、なんでお礼なの。私も嬉しいのに。",id:"Ufufu, kenapa terima kasih. Aku juga senang kok.",expr:"malu",voice:"ufufu"},
 {name:"由比ヶ浜さん",jp:"そうよ。これからは雨の日も、晴れの日も隣ね。",id:"Iya. Mulai sekarang, hari hujan maupun cerah, tetap di sebelah ya.",expr:"cheerful",voice:"sou-yo"},
 {jp:"「はい。雨の日も、晴れの日も」",id:"“Iya. Hari hujan maupun hari cerah.”"},
 {jp:"彼女は嬉しそうに、少しだけ身を寄せた。",id:"Dia dengan senang sedikit mendekatkan badan."},
 {jp:"帰りは一つの傘で駅まで歩いた。今度は、肩が触れても離れなかった。",id:"Pulang kami berjalan ke stasiun dengan satu payung. Kali ini, meski bahu bersentuhan, kami nggak menjauh.",cg:"sepayungPulang",hideSprite:true,bg:"stasiunHujan"},

 {eyecatch:"恋人から、家族へ",eyecatchId:"Dari Kekasih, Menuju Keluarga",bg:"jalanStasiun",amb:"jangkrik",bgm:"cerah",jp:"恋人になって、最初の帰り道。夕方の住宅街を、二人で歩いていた。",id:"Jalan pulang pertama setelah jadi kekasih. Kami berjalan berdua di perumahan sore hari.",expr:"date-malu"},
 {jp:"彼女の手が、私の手のすぐ隣で揺れていた。あと少しで、触れる距離だった。",id:"Tangannya bergoyang tepat di sebelah tanganku. Sedikit lagi, jarak yang bisa disentuh.",expr:"date-malu"},
 {name:"由比ヶ浜さん",jp:"ねえ、比企谷くん。……手、どうするの？",id:"Hei, Hikigaya-kun. …tangannya, gimana?",expr:"date-teasing",voice:"nee-hikigaya"},
 {choice:[
   {jp:"「つないでも、いいですか」",id:"“Boleh kugenggam?”",fx:{love:1,trust:1},goto:"pm1a"},
   {jp:"そっと指先だけ触れる",id:"Menyentuh ujung jarinya pelan-pelan",fx:{love:1,open:1},goto:"pm1b"},
   {jp:"「緊張してて、無理です」",id:"“Aku gugup, nggak sanggup.”",fx:{open:1},goto:"pm1c"}]},
 {label:"pm1a",name:"由比ヶ浜さん",jp:"ふふ、いいよ。……やっと聞いてくれた。",id:"Hehe, boleh. …akhirnya kamu bertanya juga.",expr:"date-malu",voice:"ii-yo",fx:"heartbeat",goto:"pm2"},
 {label:"pm1b",name:"由比ヶ浜さん",jp:"えへへ。……ねえ、手、つないで？",id:"Ehehe. …hei, genggam tanganku ya?",expr:"date-cheerful",voice:"te-tsunaide",fx:"heartbeat",goto:"pm2"},
 {label:"pm1c",name:"由比ヶ浜さん",jp:"もう、正直でいいよ。……じゃあ、私が勇気を出すのよ。",id:"Aduh, jujur itu bagus. …kalau begitu, aku yang memberanikan diri ya.",expr:"date-teasing",goto:"pm2",voice:"mou-only"},
 {label:"pm2",jp:"温かい手が、私の手を包んだ。夕日の住宅街が、少しだけ温かく見えた。",id:"Tangan hangatnya membungkus tanganku. Jalan perumahan di cahaya sore terasa sedikit lebih hangat.",cg:"genggamTangan",hideSprite:true},
 {jp:"指先が、そっと絡んだ。",id:"Ujung jari kami perlahan bertaut."},
 {jp:"恋人になるって、こういうことかと思った。",id:"Jadi kekasih itu seperti ini ya, pikirku."},
 {name:"由比ヶ浜さん",jp:"えへへ。……手、温かいね。",id:"Ehehe. …tanganmu hangat ya.",expr:"date-malu",voice:"ehehe"},
 {name:"由比ヶ浜さん",jp:"……ねえ、手、つないでてね。駅まで、ずっとこのまま。",id:"…hei, tetap genggam tanganku ya. Sampai stasiun, terus begini.",expr:"date-malu",voice:"te-tsunaide"},
 {jp:"改札の前で、彼女は名残惜しそうに手を離した。",id:"Di depan gerbang tiket, dia melepaskan tangan dengan enggan.",expr:"date-lembut",bg:"stasiunSenja",amb:"kereta"},
 {jp:"離れた手が、急に寂しくなった。",id:"Tangan yang terlepas tiba-tiba terasa sepi."},
 {jp:"「来週も、つないでいいですか」",id:"“Minggu depan boleh kugenggam lagi?”"},
 {name:"由比ヶ浜さん",jp:"うふふ、いいよ。……いつでもね。",id:"Ufufu, boleh. …kapan pun ya.",expr:"date-cheerful",voice:"ufufu"},
 {name:"由比ヶ浜さん",jp:"じゃあね。来週の土曜日、水族館、忘れないでね。",id:"Sampai jumpa. Sabtu minggu depan, akuarium, jangan lupa ya.",expr:"date-cheerful",voice:"mata-ne"},
 {jp:"電車に乗ってからも、手の温かさだけが残っていた。",id:"Setelah naik kereta pun, hanya kehangatan tangannya yang tertinggal.",hideSprite:true},
 {eyecatch:"翌週の土曜日",eyecatchId:"Sabtu Minggu Berikutnya — Akuarium",bg:"akuariumBg",amb:"akuarium",bgm:"akuarium",jp:"翌週の土曜日、水族館。青いトンネルの中で、魚の影がゆっくり泳いでいた。",id:"Sabtu minggu berikutnya, akuarium. Di dalam terowongan biru, bayangan ikan berenang pelan.",expr:"akuarium-cheerful"},
 {jp:"彼女は青いワンピースで、ガラスに手を当てて見上げていた。",id:"Dia memakai gaun biru, menempelkan tangan ke kaca dan menengadah.",cg:"akuarium",hideSprite:true},
 {name:"由比ヶ浜さん",jp:"わあ……。ねえ、比企谷くん、あのクラゲ、光ってるよ。",id:"Wah…. Hei, Hikigaya-kun, ubur-ubur itu bercahaya loh.",expr:"akuarium-cheerful",voice:"nee-hikigaya"},
 {choice:[
   {jp:"「青い光、似合ってますよ」",id:"“Kamu juga cocok dengan cahaya biru.”",fx:{love:1,trust:1},goto:"pm3a"},
   {jp:"「魚より、顔を見てました」",id:"“Daripada ikan, aku melihat wajahmu.”",fx:{love:1,open:1},goto:"pm3b"},
   {jp:"「クラゲって、刺すんですよね」",id:"“Ubur-ubur itu menyengat ya.”",fx:{force:1},goto:"pm3c"}]},
 {label:"pm3a",name:"由比ヶ浜さん",jp:"えへへ。……じゃあ、この服で来てよかった。",id:"Ehehe. …kalau begitu, bagus aku datang pakai baju ini.",expr:"akuarium-malu",voice:"ehehe",fx:"heartbeat",goto:"pm4"},
 {label:"pm3b",name:"由比ヶ浜さん",jp:"もう、そういうこと言うの、ずるいよ。",id:"Aduh, bilang begitu itu curang loh.",expr:"akuarium-malu",fx:"heartbeat",goto:"pm4",voice:"mou"},
 {label:"pm3c",name:"由比ヶ浜さん",jp:"ふふ、ロマンがないなあ。……でも、らしいね。",id:"Hehe, nggak romantis ya. …tapi khas kamu.",expr:"akuarium-teasing",voice:"fufu",goto:"pm4"},
 {label:"pm4",jp:"暗い水槽の前で、彼女は自然に私の袖を掴んだ。",id:"Di depan akuarium gelap, dia dengan alami memegang lengan bajuku.",expr:"akuarium-lembut"},
 {jp:"青い光の中で、彼女の横顔が静かだった。",id:"Dalam cahaya biru, wajah sampingnya tenang."},
 {jp:"魚の影が、二人の上をゆっくり過ぎていった。",id:"Bayangan ikan perlahan melewati kami berdua."},
 {name:"由比ヶ浜さん",jp:"迷子にならないように、ね。",id:"Biar nggak tersesat ya.",expr:"akuarium-malu"},
 {jp:"掴む力は弱いのに、離れたくない理由には十分だった。",id:"Genggamannya lemah, tapi cukup jadi alasan untuk nggak menjauh."},
 {name:"由比ヶ浜さん",jp:"ねえ、今度はうちで一緒にごはん作らない？　二人で、台所に立ってみたいの。",id:"Hei, lain kali masak bareng di rumahku yuk? Aku pengin berdiri di dapur berdua denganmu.",expr:"akuarium-lembut",voice:"nee"},
 {jp:"出口の明かりが見えるまで、私たちはゆっくり歩いた。",id:"Sampai cahaya pintu keluar terlihat, kami berjalan pelan-pelan.",hideSprite:true},
 {name:"由比ヶ浜さん",jp:"ねえ、今日はありがとう。楽しかったよ。",id:"Hei, makasih hari ini. Menyenangkan loh.",expr:"akuarium-cheerful",voice:"arigatou"},
 {jp:"「こちらこそ。……また来ましょう」",id:"“Sama-sama. …datang lagi yuk.”"},
 {name:"由比ヶ浜さん",jp:"じゃあね。来週の夕方、私の家でね。エプロン、用意しておくから。",id:"Sampai jumpa. Sore minggu depan, di rumahku ya. Celemek kusiapkan.",expr:"akuarium-cheerful",voice:"mata-ne"},
 {eyecatch:"一週間後",eyecatchId:"Satu Minggu Kemudian — Masak Berdua",bg:"jalanStasiun",amb:"none",bgm:"apartemen",jp:"一週間後の夕方、彼女のマンションでインターホンを押すと、ドアの向こうから彼女の声がした。",id:"Sore satu minggu kemudian di apartemennya, saat menekan interkom terdengar suaranya dari balik pintu.",hideSprite:true,sfx:"synth:intercom"},
 {jp:"台所で、エプロン姿の彼女が味見の小皿を差し出した。",expr:"celemek-lembut",id:"Di dapur, dia yang memakai celemek menyodorkan piring kecil untuk mencicipi.",bg:"dapurSore",amb:"dapur"},
 {name:"由比ヶ浜さん",jp:"はい、あーん。……味、どうかな。",id:"Nih, aaan. …rasanya gimana?",expr:"celemek-teasing",voice:"ehehe"},
 {jp:"「おいしいです。塩加減がちょうどいい」",id:"“Enak. Garamnya pas.”",expr:"celemek-malu"},
 {name:"由比ヶ浜さん",jp:"うふふ。……じゃあ、盛り付けはお願いね。二人で作ると、おいしくなるね。",id:"Ufufu. …kalau begitu penyajiannya tolong ya. Kalau dibuat berdua, jadi lebih enak ya.",expr:"celemek-cheerful",voice:"ufufu"},
 {label:"pm6",jp:"二人で食卓に座ると、窓の外で雨音が強くなった。",id:"Saat kami duduk di meja makan, suara hujan di luar jendela menguat.",bg:"ruangMakan",amb:"hujan",expr:"celemek-lembut"},
 {name:"由比ヶ浜さん",jp:"うふふ、二人で作ると、やっぱりおいしいね。",id:"Ufufu, kalau dibuat berdua memang enak ya.",expr:"celemek-cheerful",voice:"fufu"},
 {jp:"食卓の向こうの笑顔が、雨音を遠くした。",id:"Senyum di seberang meja menjauhkan suara hujan."},
 {name:"由比ヶ浜さん",jp:"あら、すごい雨。……電車、止まってるかもね。",id:"Ara, hujannya deras. …keretanya mungkin berhenti ya.",expr:"celemek-khawatir",voice:"sugoi"},
 {jp:"スマホを確認すると、電車は止まっていた。帰る方法が、なかった。",id:"Saat mengecek HP, kereta berhenti beroperasi. Nggak ada cara pulang.",hideSprite:true},
 {choice:[
   {jp:"「ソファで寝ます。朝まで、ここで」",id:"“Aku tidur di sofa. Sampai pagi, di sini.”",fx:{trust:1,open:1},goto:"pm7a"},
   {jp:"「雨が弱まるまで、待たせてください」",id:"“Biarkan aku menunggu sampai hujan reda.”",fx:{trust:1},goto:"pm7b"},
   {jp:"「じゃあ、同じ部屋で」",id:"“Kalau begitu, sekamar saja.”",fx:{force:1,trust:-1},goto:"pm7c"}]},
 {label:"pm7a",name:"由比ヶ浜さん",jp:"ふふ、じゃあ毛布持ってくるね。……朝ごはん、一緒に食べよ。",id:"Hehe, kalau begitu kuambilkan selimut. …sarapan bareng ya.",expr:"celemek-malu",voice:"fufu",goto:"pm8"},
 {label:"pm7b",name:"由比ヶ浜さん",jp:"いいよ。……でも、無理に帰らなくていいのよ。",id:"Boleh. …tapi nggak usah memaksakan pulang ya.",expr:"celemek-lembut",goto:"pm7b2",voice:"ii-yo"},
 {label:"pm7c",name:"由比ヶ浜さん",jp:"もう、それはダメ。……ソファなら、いいよ。",id:"Aduh, itu nggak boleh. …kalau sofa, boleh.",expr:"celemek-teasing",goto:"pm8",voice:"mou-only"},
 {label:"pm7b2",jp:"雨は弱まるどころか強くなり、電車も止まったままだった。結局、泊まることになった。",id:"Hujan bukannya reda malah makin deras, kereta pun masih berhenti. Akhirnya aku jadi menginap.",hideSprite:true,goto:"pm8"},
 {label:"pm8",bg:"ruangSantai",amb:"hujan",bgm:"ciuman",jp:"彼女は部屋着に着替えて戻ってきた。毛布と枕は、ソファの上に置かれていた。",id:"Dia kembali setelah berganti pakaian rumah. Selimut dan bantal sudah diletakkan di sofa.",hideSprite:true},
 {jp:"結んでいた桃色の髪は解かれ、肩から背中へ長く流れていた。",id:"Rambut peach yang biasanya diikat kini terurai, mengalir panjang dari bahu ke punggungnya.",cg:"rambutTerurai",hideSprite:true,fx:"warm"},
 {jp:"初めて見る姿に、言葉が出てこなかった。",id:"Melihatnya begitu untuk pertama kali, aku kehabisan kata-kata.",cg:"rambutTerurai",hideSprite:true},
 {jp:"いつもの優しい彼女が、今夜は少し大人びて見えた。",id:"Dia yang biasanya lembut, malam ini terlihat sedikit lebih dewasa.",cg:"rambutTerurai",hideSprite:true},
 {name:"由比ヶ浜さん",jp:"……そんなに見たら、照れちゃうよ？",id:"…kalau dilihat segitunya, aku malu loh?",cg:"rambutTerurai",hideSprite:true,voice:"ehehe"},
 {name:"由比ヶ浜さん",jp:"はい、ここが今日のあなたの席。……寒くない？",id:"Nih, ini tempatmu malam ini. …nggak kedinginan?",expr:"roomwear-panjang-cheerful"},
 {jp:"ソファに座って雨音を聞いていたら、彼女が隣に座った。肩と肩の距離が、少しずつ近くなった。",id:"Saat duduk di sofa mendengarkan suara hujan, dia duduk di sebelahku. Jarak bahu kami perlahan mendekat.",expr:"roomwear-panjang-malu"},
 {name:"由比ヶ浜さん",jp:"ねえ、比企谷くん。……目、閉じて？",id:"Hei, Hikigaya-kun. …tutup mata ya?",expr:"roomwear-panjang-malu",voice:"nee-hikigaya"},
 {jp:"心臓の音がうるさかった。雨音より、ずっと近くで。",id:"Suara jantungku berisik. Jauh lebih dekat daripada suara hujan.",hideSprite:true,fx:"heartbeat"},
 {jp:"……ちゅっ。柔らかい感触が、唇に触れて、すぐに離れた。",id:"…chu. Sentuhan lembut menyentuh bibirku, lalu segera menjauh.",cg:"ciumanPertama",hideSprite:true,voice:"chuu",fx:"heartbeat"},
 {name:"由比ヶ浜さん",jp:"えへへ。……初めてのキス、だね。私たち。",id:"Ehehe. …ciuman pertama kita, ya.",expr:"roomwear-panjang-malu",voice:"ehehe",fx:"warm"},
 {choice:[
   {jp:"「もう一回、いいですか」",id:"“Sekali lagi, boleh?”",fx:{love:1,trust:1},goto:"pm9a"},
   {jp:"「ありがとう。この気持ち、大事にします」",id:"“Makasih. Perasaan ini akan kujaga baik-baik.”",fx:{love:1,open:1},goto:"pm9b"},
   {jp:"何も言えず、頷くだけだった",id:"Nggak bisa bilang apa-apa, hanya mengangguk",fx:{open:1},goto:"pm9c"}]},
 {label:"pm9a",name:"由比ヶ浜さん",jp:"もう、欲張り。……今日は、ここまで。",id:"Aduh, serakah. …hari ini sampai sini saja.",expr:"roomwear-panjang-teasing",fx:"heartbeat",goto:"pm10",voice:"mou"},
 {label:"pm9b",name:"由比ヶ浜さん",jp:"……じゃあ、私も大事にするね。",id:"…kalau begitu aku juga akan menjaga perasaan ini.",expr:"roomwear-panjang-lembut",fx:"warm",goto:"pm10"},
 {label:"pm9c",name:"由比ヶ浜さん",jp:"ふふ、顔、真っ赤だよ。……私も、だけど。",id:"Hehe, wajahmu merah banget. …aku juga sih.",expr:"roomwear-panjang-malu",voice:"fufu",fx:"heartbeat",goto:"pm10"},
 {label:"pm10",jp:"その夜、私はソファで眠った。彼女は自分の部屋で。雨音だけが、二人を包んでいた。",id:"Malam itu aku tidur di sofa. Dia di kamarnya sendiri. Hanya suara hujan yang membungkus kami berdua.",hideSprite:true},
 {jp:"唇の感触が、まだ少し残っていた。",id:"Sensasi di bibirku masih sedikit tertinggal.",hideSprite:true},
 {jp:"眠れない理由が、今日は嬉しいものだった。",id:"Malam ini aku nggak bisa tidur karena alasan yang menyenangkan.",hideSprite:true},
 {eyecatch:"翌朝",eyecatchId:"Pagi Berikutnya",bg:"dapur",amb:"dapur",bgm:"cerah",jp:"翌朝、味噌汁の匂いで目が覚めた。彼女が台所で笑っていた。",id:"Pagi berikutnya, aku terbangun oleh bau sup miso. Dia tersenyum di dapur.",cg:"pagiMiso",hideSprite:true},
 {name:"由比ヶ浜さん",jp:"おはよう。よく眠れた？",id:"Selamat pagi. Tidurnya nyenyak?",expr:"celemek-cheerful",voice:"ohayo"},
 {jp:"誰かの朝ごはんの匂いで起きるなんて、いつぶりだろう。",id:"Terbangun oleh bau sarapan buatan seseorang, sudah berapa lama ya."},
 {jp:"台所から、食器の小さな音が聞こえた。",id:"Dari dapur terdengar suara kecil peralatan makan."},
 {name:"由比ヶ浜さん",jp:"はい、お味噌汁。熱いから気をつけてね。",id:"Nih, sup miso. Panas, hati-hati ya.",cg:"pagiMiso",hideSprite:true},
 {jp:"「いただきます。……おいしいです」",id:"“Selamat makan. …enak.”"},
 {name:"由比ヶ浜さん",jp:"うふふ。……じゃあ、また作るね。",id:"Ufufu. …kalau begitu, kubuatkan lagi ya.",expr:"celemek-malu",voice:"ufufu"},
 {jp:"朝ごはんの温かさが、昨日の夜を本物にした。",id:"Kehangatan sarapan membuat malam kemarin terasa nyata."},
 {name:"由比ヶ浜さん",jp:"いってらっしゃい。気をつけてね。",id:"Hati-hati di jalan ya.",expr:"celemek-teasing",voice:"itterasshai"},
 {jp:"玄関で靴を履いていると、彼女は名残惜しそうに手を振った。",id:"Saat aku memakai sepatu di pintu masuk, dia melambai seolah enggan berpisah.",expr:"celemek-melambai"},
 {name:"由比ヶ浜さん",jp:"じゃあね。ざんねんだけど、今日はここまで。……また、泊まりに来てもいいよ。ソファならね。",id:"Sampai jumpa. Sayang sekali, hari ini sampai sini. …boleh menginap lagi loh. Kalau di sofa ya.",expr:"celemek-teasing",voice:"zannen"},
 {eyecatch:"数日後",eyecatchId:"Beberapa Hari Kemudian — Bertemu Yui",bg:"ruangSantai",amb:"rumahJam",bgm:"apartemen",jp:"数日後、彼女の家で彼女は少し緊張していた。娘の結衣に、私たちのことを話す日だった。",id:"Beberapa hari kemudian, di rumahnya dia agak tegang. Hari ini kami akan memberi tahu Yui soal hubungan kami.",expr:"malu"},
 {jp:"インターホンが鳴った。彼女は私の袖を、小さく掴んだ。",id:"Interkom berbunyi. Dia memegang lengan bajuku pelan.",expr:"malu",sfx:"synth:intercom"},
 {name:"由比ヶ浜さん",jp:"大丈夫。……きっと、大丈夫だよね。",id:"Nggak apa-apa. …pasti nggak apa-apa kan.",expr:"malu",voice:"daijoubu"},
 {jp:"「大丈夫です。隣にいますから」",id:"“Nggak apa-apa. Aku di sebelahmu.”"},
 {jp:"娘は遠くの町で働いていて、帰ってくるのは久しぶりだった。",id:"Anaknya bekerja di kota jauh, dan kepulangannya kali ini setelah lama nggak pulang."},
 {jp:"朝から彼女は何度も時計を見ていた。私のほうが、落ち着かなかった。",id:"Sejak pagi dia berulang kali melihat jam. Akulah yang lebih gelisah."},
 {jp:"正直、怖かった。同級生だった男が、母親の隣にいる。結衣がどう思うか、分からなかった。",id:"Jujur, aku takut. Laki-laki yang dulu teman sekelasnya, kini ada di sebelah ibunya. Aku nggak tahu Yui akan berpikir apa."},
 {jp:"彼女を困らせたくなかった。結衣との関係を、壊したくなかった。",id:"Aku nggak mau membuatnya serba salah. Aku nggak mau merusak hubungannya dengan Yui."},
 {jp:"ドアが開いて、結衣が立っていた。私を見て、動きが止まった。",id:"Pintu terbuka dan Yui berdiri di sana. Melihatku, gerakannya berhenti.",hideSprite:true},
 {jp:"結衣は私たちを見て、足を止めた。",id:"Yui melihat kami dan berhenti melangkah."},
 {jp:"少しの間、誰も何も言わなかった。",id:"Sesaat, nggak ada yang bicara."},
 {jp:"彼女は私の袖を掴んだまま、少し震える声で言った。「結衣。大事な人なの」",id:"Sambil memegang lengan bajuku, dia berkata dengan suara sedikit gemetar. “Yui. Dia orang penting buat Mama.”",expr:"malu"},
 {jp:"彼女の声は少し震えていた。",id:"Suaranya sedikit bergetar."},
 {jp:"結衣は二人を見比べて、しばらく黙っていた。",id:"Yui memandangi kami berdua bergantian dan diam cukup lama."},
 {jp:"「久しぶり。……話、聞いてくれるか」",id:"“Sudah lama ya. …mau dengarkan penjelasanku?”"},
 {jp:"結衣が口を開いた。「いつから？　ママ、本当に幸せなの？」",id:"Yui membuka mulut. “Sejak kapan? Mama benar-benar bahagia?”"},
 {jp:"「数か月前から。幸せかどうかは、彼女に聞いてほしい」",id:"“Sejak beberapa bulan lalu. Bahagia atau nggak, tanyakan langsung padanya.”"},
 {jp:"彼女は恥ずかしそうに笑って、小さく頷いた。",id:"Dia tersenyum malu dan mengangguk kecil.",expr:"malu"},
 {jp:"結衣の表情が、少しだけ緩んだ。空気が、ほどけていった。",id:"Ekspresi Yui sedikit melunak. Suasana pun mencair.",expr:"lembut"},
 {jp:"結衣は彼女を抱きしめた。「ママが笑ってるなら、いいよ」",id:"Yui memeluknya. “Kalau Mama tersenyum, nggak apa-apa.”",cg:"ketemuYui",hideSprite:true,fx:"warm"},
 {jp:"結衣はにやにやしながら、私を見た。",id:"Yui menatapku sambil menyeringai.",cg:"yuiClose",hideSprite:true},
 {quote:true,jp:"「……ママを、よろしくね」と、からかうように言った。",id:"“…titip Mama ya,” katanya menggoda.",cg:"yuiClose",hideSprite:true},
 {jp:"彼女の目に、涙が少し浮かんでいた。",id:"Di matanya, air mata sedikit menggenang."},
 {name:"由比ヶ浜さん",jp:"よかった。……本当に、よかった。",id:"Syukurlah. …benar-benar syukurlah.",expr:"malu"},
 {jp:"認めてもらえることが、こんなに嬉しいなんて。",id:"Direstui itu ternyata semenyenangkan ini."},
 {jp:"肩の力が、やっと抜けた。ずっと張っていた糸が、ほどけたみたいだった。",id:"Bahuku akhirnya rileks. Rasanya seperti benang yang terus tegang akhirnya terlepas."},
 {jp:"彼女の笑顔を見て、思った。これで、堂々と隣にいられる。",id:"Melihat senyumnya, aku berpikir. Sekarang aku bisa berada di sebelahnya tanpa ragu."},
 {name:"由比ヶ浜さん",jp:"えへへ。……結衣に認めてもらえたら、もう家族みたいだね。",id:"Ehehe. …kalau sudah direstui Yui, rasanya sudah seperti keluarga ya.",expr:"malu",voice:"ehehe",fx:"warm"},
 {jp:"帰りは駅まで彼女が送ってくれた。ずっと私の袖を掴んでいて、嬉しさが手から伝わってきた。",id:"Pulangnya dia mengantarku sampai stasiun. Dia terus memegang lengan bajuku, dan rasa senangnya terasa dari tangannya.",hideSprite:true},
 {eyecatch:"一か月後",eyecatchId:"Satu Bulan Kemudian — Kursi Sebelah",bg:"kafeHujan",amb:"hujan",bgm:"lamaran",jp:"一か月後、雨のカフェ。いつもの窓際の席に、彼女がいた。",id:"Satu bulan kemudian, kafe saat hujan. Dia ada di kursi dekat jendela yang biasa.",expr:"lembut"},
 {name:"由比ヶ浜さん",jp:"あら、比企谷くん。今日も雨宿り？　隣、空いてるよ。",id:"Ara, Hikigaya-kun. Hari ini juga berteduh? Sebelahku kosong loh.",expr:"teasing",voice:"ara-hikigaya"},
 {jp:"私は隣に座った。ポケットの中の小さな箱が、やけに重かった。",id:"Aku duduk di sebelahnya. Kotak kecil di sakuku terasa sangat berat.",expr:"lembut"},
 {jp:"何度も練習した言葉が、頭の中でほどけていく。",id:"Kata-kata yang kulatih berkali-kali terurai di kepala."},
 {name:"由比ヶ浜さん",jp:"あらあら、緊張してる。……大丈夫、私は逃げないから。",id:"Ara ara, kamu tegang. …nggak apa-apa, aku nggak akan kabur kok.",expr:"lembut",voice:"ara-ara"},
 {jp:"彼女は私の顔を覗き込み、静かに待ってくれた。",id:"Dia menatap wajahku dan menunggu dengan tenang."},
 {jp:"心臓の音が、雨音より大きかった。",id:"Suara jantungku lebih keras dari hujan."},
 {jp:"逃げるな。今日こそ、伝えると決めた。",id:"Jangan kabur. Hari ini harus kusampaikan. Begitu tekadku."},
 {choice:[
   {jp:"「隣の席じゃなくて、家族になってください」",id:"“Bukan cuma di kursi sebelahku — jadilah keluargaku.”",fx:{love:2,trust:1},goto:"pm11a"},
   {jp:"「結婚してください。ずっと、隣で」",id:"“Menikahlah denganku. Selamanya, di sebelahku.”",fx:{love:2,open:1},goto:"pm11b"},
   {jp:"箱を開けて、言葉が出てこなかった",id:"Membuka kotaknya, tapi kata-kata nggak kunjung keluar",fx:{trust:1},goto:"pm11c"}]},
 {label:"pm11a",name:"由比ヶ浜さん",jp:"……え。家族、って。……本当に？",id:"…eh. Keluarga, maksudmu. …sungguhan?",expr:"kaget",voice:"eh",fx:"shake-soft",goto:"pm12"},
 {label:"pm11b",name:"由比ヶ浜さん",jp:"……結婚。……私で、いいの？",id:"…menikah. …denganku, boleh?",expr:"malu",fx:"heartbeat",goto:"pm12",voice:"un"},
 {label:"pm11c",name:"由比ヶ浜さん",jp:"……指輪。……ねえ、言葉も、聞かせて？",id:"…cincin. …hei, kata-katanya juga, ucapkan dong?",expr:"malu",fx:"heartbeat",goto:"pm11c2",voice:"nee"},
 {label:"pm11c2",jp:"「結婚してください。ずっと、隣にいてください」",id:"“Menikahlah denganku. Tolong tetap di sebelahku selamanya.”",goto:"pm12"},
 {label:"pm12",jp:"彼女は目を見開いたまま、私を見ていた。",id:"Dia menatapku dengan mata membelalak."},
 {jp:"彼女は両手で口を覆い、涙を浮かべて笑った。",id:"Dia menutup mulut dengan dua tangan, tersenyum sambil berlinang air mata.",cg:"lamaran",hideSprite:true,fx:"warm"},
 {jp:"雨のカフェで、一番温かい顔だった。",id:"Wajah paling hangat di kafe hujan itu.",cg:"lamaran",hideSprite:true},
 {name:"由比ヶ浜さん",jp:"うん。……うん、大好き。私でよければ、一生、隣にいるのよ。",id:"Iya. …iya, aku sayang banget sama kamu. Kalau denganku boleh, seumur hidup aku di sebelahmu ya.",expr:"malu",voice:"daisuki",fx:"heartbeat"},
 {jp:"指輪が彼女の指に収まった。隣の席は、その日、家族の席になった。",id:"Cincin itu melingkar di jarinya. Kursi sebelah, hari itu, jadi tempatnya dalam keluarga kami.",hideSprite:true},
 {name:"由比ヶ浜さん",jp:"えへへ。……指輪、きれいだね。",id:"Ehehe. …cincinnya indah ya.",expr:"malu",voice:"ehehe"},
 {jp:"雨の音が、二人を祝福している気がした。",id:"Suara hujan terasa memberkati kami berdua.",hideSprite:true},
 {eyecatch:"三か月後",eyecatchId:"Tiga Bulan Kemudian — Pernikahan",bg:"kapel",amb:"none",bgm:"epilog",jp:"三か月後、小さな結婚式の日が来た。結衣が一番前の席で泣いていた。",id:"Tiga bulan kemudian, hari pernikahan kecil kami tiba. Yui menangis di kursi paling depan.",hideSprite:true},
 {jp:"白いドレスの彼女は、花束を両手で持って、涙を浮かべて笑った。",id:"Dia dalam gaun putih memegang buket dengan dua tangan dan tersenyum berlinang air mata.",cg:"pernikahan",hideSprite:true,fx:"warm"},
 {jp:"その姿に、言葉を失った。",id:"Melihat sosok itu, aku kehilangan kata-kata.",hideSprite:true},
 {jp:"雨宿りの隣が、花嫁になるなんて。",id:"Orang yang dulu duduk di sebelahku saat berteduh, kini jadi pengantinku.",hideSprite:true},
 {name:"由比ヶ浜さん",jp:"ねえ、比企谷くん。……一生、隣でいい？",id:"Hei, Hikigaya-kun. …boleh aku di sebelahmu seumur hidup?",hideSprite:true,voice:"nee-hikigaya",cg:"pernikahan"},
 {choice:[
   {jp:"「一生、隣にいます」",id:"“Seumur hidup, aku di sebelahmu.”",fx:{love:2,trust:1},goto:"pw1a"},
   {jp:"「隣の席は、もう予約済みです」",id:"“Kursi di sebelahku sudah kureservasi untukmu, selamanya.”",fx:{love:1,open:1},goto:"pw1b"},
   {jp:"言葉より先に、手を握った",id:"Sebelum kata-kata, kugenggam tangannya",fx:{love:1,trust:1},goto:"pw1c"}]},
 {label:"pw1a",name:"由比ヶ浜さん",jp:"えへへ。……じゃあ、約束だね。",id:"Ehehe. …kalau begitu, janji ya.",hideSprite:true,voice:"ehehe",fx:"heartbeat",goto:"pw2",cg:"pernikahan"},
 {label:"pw1b",name:"由比ヶ浜さん",jp:"ふふ、予約ね。……キャンセル禁止だよ。",id:"Hehe, reservasi ya. …nggak boleh dibatalkan loh.",hideSprite:true,voice:"fufu",fx:"warm",goto:"pw2",cg:"pernikahan"},
 {label:"pw1c",name:"由比ヶ浜さん",jp:"……うん。伝わったよ。",id:"…iya. Sampai kok maksudnya.",hideSprite:true,fx:"heartbeat",goto:"pw2",cg:"pernikahan",voice:"un"},
 {label:"pw2",jp:"結婚指輪が、二人の指に収まった。雨宿りの隣は、家族の隣になった。",id:"Cincin kawin melingkar di jari kami berdua. Orang yang dulu di sebelahku saat berteduh, kini jadi keluargaku.",hideSprite:true,cg:"pernikahan"},
 {jp:"披露宴では、みんなが拍手をしてくれた。結衣は嬉し泣きしながら、何度も頷いていた。",id:"Di resepsi, semua bertepuk tangan. Yui menangis bahagia sambil mengangguk berkali-kali.",cg:"resepsi",hideSprite:true,fx:"warm",sfx:"synth:clap"},
 {name:"由比ヶ浜さん",jp:"えへへ、みんな、ありがとう。……ねえ、幸せって、こんな顔なんだね。",id:"Ehehe, semuanya, terima kasih. …hei, bahagia itu wajahnya seperti ini ya.",hideSprite:true,voice:"ehehe",cg:"resepsi"},
 {jp:"式の帰り、彼女は私の腕にそっと手を添えた。二人で、新しい家に帰った。",id:"Sepulang acara, dia menempelkan tangannya di lenganku. Kami pulang berdua ke rumah baru kami.",hideSprite:true},
 {name:"由比ヶ浜さん",jp:"ねえ、今日から家族だね。……よろしくね。",id:"Hei, mulai hari ini kita keluarga ya. …selamat menjalani hidup bersama ya.",expr:"malu",bg:"ruangSantai",amb:"rumahJam",voice:"nee-nee"},
 {jp:"今日から、彼女は比企谷さんになった。",id:"Mulai hari ini, dia menjadi Nyonya Hikigaya.",hideSprite:true},
 {jp:"「こちらこそ。ずっと、隣で」",id:"“Sama-sama. Selamanya, di sebelahmu.”"},
 {eyecatch:"翌朝",eyecatchId:"Pagi Berikutnya — Dapur Kami",bg:"dapur",amb:"dapur",bgm:"cerah",jp:"翌朝、味噌汁の匂いで目が覚めた。台所で、エプロン姿の妻が笑っていた。",id:"Pagi berikutnya, aku terbangun oleh bau sup miso. Di dapur, dia yang memakai celemek tersenyum.",expr:"celemek-cheerful"},
 {name:"比企谷さん",jp:"おはよう。……夫婦の朝ごはん、初めてだね。",id:"Selamat pagi. …sarapan suami istri, pertama kali ya.",expr:"celemek-malu",voice:"ohayo"},
 {jp:"妻はトレーを置いて、少しだけ目を閉じた。",id:"Dia meletakkan nampan dan memejamkan mata sebentar.",cg:"pagiDapur",hideSprite:true},
 {jp:"妻のおでこに、そっと唇を触れさせた。……ちゅっ、と小さな音がした。",id:"Kusentuhkan bibir pelan ke keningnya. …chu, terdengar suara kecil.",hideSprite:true,voice:"sfx-ciuman",fx:"heartbeat"},
 {name:"比企谷さん",jp:"えへへ。……大好き。毎朝、これがいいな。",id:"Ehehe. …sayang banget. Setiap pagi begini ya.",expr:"celemek-malu",voice:"daisuki",fx:"warm"},
 {choice:[
   {jp:"「毎朝、約束する」",id:"“Setiap pagi, kujanjikan.”",fx:{love:1,trust:1},goto:"pw3a"},
   {jp:"「じゃあ、明日はあなたから」",id:"“Kalau begitu besok giliranmu.”",fx:{love:1,open:1},goto:"pw3b"},
   {jp:"「味噌汁、冷めちゃうよ」",id:"“Sup misonya keburu dingin loh.”",fx:{love:1},goto:"pw3c"}]},
 {label:"pw3a",name:"比企谷さん",jp:"覚えておくからね。",id:"Kuingat loh.",expr:"celemek-cheerful",goto:"pw4"},
 {label:"pw3b",name:"比企谷さん",jp:"もう、じゃあ明日は私から、ね。",id:"Aduh, kalau begitu besok giliranku ya.",expr:"celemek-teasing",goto:"pw4"},
 {label:"pw3c",name:"比企谷さん",jp:"ふふ、はいはい。座って、隣。",id:"Hehe, iya iya. Duduk, di sebelah.",expr:"celemek-lembut",voice:"fufu",goto:"pw4"},
 {label:"pw4",jp:"二人で朝ごはんを食べた。外は晴れていて、雨宿りの理由はもうなかった。",id:"Kami sarapan berdua. Di luar cerah, alasan berteduh sudah nggak ada lagi.",expr:"celemek-lembut"},
 {name:"比企谷さん",jp:"夫婦の朝ごはんって、静かでいいね。",id:"Sarapan berdua sebagai suami istri itu tenang dan menyenangkan ya.",expr:"celemek-lembut"},
 {jp:"食器の音さえ、生活の音に聞こえた。",id:"Suara alat makan pun terasa seperti tanda rumah yang hidup."},
 {jp:"玄関で妻はエプロンのまま手を振った。",id:"Di pintu masuk dia melambai sambil tetap memakai celemek.",expr:"celemek-melambai"},
 {jp:"「行ってきます」",id:"“Aku berangkat.”"},
 {name:"比企谷さん",jp:"えへへ、いってらっしゃい。帰ったら、おかえりって言うからね。",id:"Ehehe, hati-hati di jalan. Nanti pulang, kubilang selamat pulang ya.",expr:"celemek-cheerful",voice:"ehehe"},
 {eyecatch:"数か月後",eyecatchId:"Beberapa Bulan Kemudian — Kabar Kecil",bg:"dapur",amb:"rumahJam",bgm:"apartemen",jp:"数か月後の夕方、台所で妻が少し緊張していた。エプロンの紐を、何度も触っていた。",id:"Sore beberapa bulan kemudian, di dapur dia agak tegang. Dia berulang kali menyentuh tali celemeknya.",expr:"celemek-malu"},
 {name:"比企谷さん",jp:"ねえ、あなた。……大事な話、いい？",id:"Hei, sayang. …boleh bicara penting?",expr:"celemek-malu",voice:"nee"},
 {jp:"妻は両手を後ろで組み、恥ずかしそうに笑った。",id:"Dia mengaitkan kedua tangan di belakang punggung dan tersenyum malu.",cg:"kabarHamil",hideSprite:true},
 {name:"比企谷さん",jp:"……赤ちゃん、できたの。私たちの、赤ちゃん。",id:"…aku hamil. Bayi kita.",expr:"celemek-malu",fx:"heartbeat",voice:"vo-hamil"},
 {jp:"言葉が、すぐには出てこなかった。",id:"Kata-kata nggak langsung keluar."},
 {jp:"嬉しさの後で、体は大丈夫かと心配が来た。年齢のことも、結衣のことも、頭をよぎった。",id:"Setelah rasa senang, datang kekhawatiran soal badannya. Soal usia, soal Yui, semuanya melintas di kepala."},
 {name:"比企谷さん",jp:"ねえ、驚かせちゃった？　……私も、最初はどきどきしたの。",id:"Hei, aku bikin kamu kaget ya? …aku juga awalnya deg-degan.",expr:"celemek-malu",voice:"nee-nee"},
 {choice:[
   {jp:"「ありがとう。……本当に、嬉しいです」",id:"“Makasih. …aku benar-benar bahagia.”",fx:{love:2,open:1},goto:"pw5a"},
   {jp:"そっと彼女を抱きしめた",id:"Memeluknya pelan-pelan",fx:{love:2,trust:1},goto:"pw5b"},
   {jp:"「まず座って。無理は禁止」",id:"“Duduk dulu. Nggak boleh memaksakan diri.”",fx:{trust:2},goto:"pw5c"}]},
 {label:"pw5a",name:"比企谷さん",jp:"えへへ。……私も、すごく嬉しい。",id:"Ehehe. …aku juga sangat bahagia.",expr:"celemek-malu",voice:"ehehe",fx:"warm",goto:"pw6"},
 {label:"pw5b",name:"比企谷さん",jp:"ぎゅっ。……心臓の音、聞こえる。安心する。",id:"Gyu. …suara jantungmu terdengar. Aku tenang.",expr:"celemek-lembut",voice:"gyuu",sfx:"sfx-peluk",fx:"heartbeat",goto:"pw6"},
 {label:"pw5c",name:"比企谷さん",jp:"もう、心配性。……でも、ありがとう。",id:"Aduh, khawatiran. …tapi makasih.",expr:"celemek-teasing",goto:"pw6",voice:"arigatou"},
 {label:"pw6",jp:"その夜、二人で病院の予約をして、これからの予定を紙に書き出した。",id:"Malam itu kami membuat janji periksa di rumah sakit dan menulis rencana ke depan di kertas.",expr:"celemek-lembut"},
 {name:"比企谷さん",jp:"予定がいっぱいだね。……楽しみ。",id:"Rencananya banyak ya. …aku menantikannya.",expr:"celemek-lembut"},
 {jp:"紙の上の文字が、家族の形に見えた。",id:"Tulisan di kertas itu terasa seperti awal sebuah keluarga."},
 {name:"比企谷さん",jp:"じゃあ、病院で落ち着いたら、赤ちゃんのものを買いに行こ？　二人でね。",id:"Kalau begitu setelah periksa di rumah sakit dan keadaan tenang, belanja keperluan bayi yuk? Berdua ya.",expr:"celemek-cheerful"},
 {eyecatch:"数週間後",eyecatchId:"Beberapa Minggu Kemudian — Belanja Bayi",bg:"deptStore",amb:"deptStoreAmb",bgm:"cerah",jp:"翌週の土曜日、デパートのベビー用品売り場。小さな靴下が並んでいた。",id:"Sabtu minggu berikutnya, bagian perlengkapan bayi di department store. Kaos kaki kecil berjejer.",cg:"belanjaBayi",hideSprite:true},
 {jp:"彼女は小さな帽子を手に取って、自分の頭に当てて笑った。",id:"Dia mengambil topi kecil, menempelkannya ke kepalanya sendiri, lalu tertawa.",cg:"belanjaBayi",hideSprite:true},
 {jp:"小さな靴下を手に取ると、指先が震えた。",id:"Saat mengambil kaos kaki kecil, ujung jariku gemetar."},
 {name:"比企谷さん",jp:"ねえ、こんなに小さいんだね。……かわいい。",id:"Hei, sekecil ini ya. …lucu.",expr:"malu",voice:"nee"},
 {jp:"「この子に会える日が、待ち遠しいよ」",id:"“Aku nggak sabar menanti hari bertemu anak ini.”"},
 {name:"比企谷さん",jp:"えへへ。……私もだよ。早く会いたいね。",id:"Ehehe. …aku juga. Pengin cepat bertemu ya.",expr:"cheerful",voice:"ehehe"},
 {name:"比企谷さん",jp:"ねえ、これかわいい。……この子、似合うかな。",id:"Hei, ini lucu. …cocok nggak ya buat anak ini?",expr:"malu",voice:"nee-nee"},
 {amb:"none",jp:"買い物袋を持って帰る道、彼女はずっとお腹を優しく触っていた。",id:"Di jalan pulang sambil membawa kantong belanja, dia terus menyentuh perutnya dengan lembut.",hideSprite:true,bg:"jalanKering"},
 {name:"比企谷さん",jp:"今日はありがとう。……帰ったら、ゆっくり休むのよ。",id:"Makasih hari ini. …sampai rumah, aku istirahat ya.",expr:"lembut",bg:"jalanKering",voice:"arigatou"},
 {jp:"買い物袋の小さな靴下が、帰り道を温かくした。",id:"Kaos kaki kecil di kantong belanja membuat jalan pulang terasa hangat.",hideSprite:true},
 {jp:"「はい。今日はゆっくりしましょう」",id:"“Iya. Hari ini santai saja yuk.”"},
 {eyecatch:"数か月後",eyecatchId:"Beberapa Bulan Kemudian — Bertiga",bg:"kafeCerah",amb:"kafeRamai",bgm:"epilog",jp:"数か月後、赤ちゃんが生まれてから初めてのカフェ。いつもの窓際の席に、三人で座った。",id:"Beberapa bulan kemudian, pertama kali ke kafe sejak bayi kami lahir. Kami duduk bertiga di kursi dekat jendela yang biasa.",expr:"lembut"},
 {jp:"彼女は赤ちゃんを抱いて、優しく笑っていた。隣の席は、もう家族の席だった。",id:"Dia menggendong bayi dan tersenyum lembut. Kursi sebelah sudah jadi tempat keluarga kami.",cg:"keluargaBayi",hideSprite:true,fx:"warm"},
 {jp:"赤ちゃんの小さな手が、彼女の指を掴んでいた。",id:"Tangan kecil bayi itu menggenggam jarinya.",hideSprite:true},
 {jp:"家族になるって、こういう景色なんだと思った。",id:"Jadi begini rasanya punya keluarga, pikirku.",hideSprite:true},
 {name:"比企谷さん",jp:"ねえ、あなた。この子も、隣が好きみたい。",id:"Hei, sayang. Anak ini juga sepertinya suka nempel di sebelah kita.",expr:"malu",voice:"nee"},
 {choice:[
   {jp:"「家族みんな、隣が定位置ですね」",id:"“Keluarga kita memang selalu berdampingan ya.”",fx:{love:1,open:1},goto:"pw7a"},
   {jp:"「雨の日も、ここに来ましょう」",id:"“Di hari hujan pun, datang ke sini yuk.”",fx:{love:1,trust:1},goto:"pw7b"},
   {jp:"赤ちゃんの小さな手を、そっと握った",id:"Menggenggam tangan kecil bayi itu pelan-pelan",fx:{love:2},goto:"pw7c"}]},
 {label:"pw7a",name:"比企谷さん",jp:"うふふ、そうだね。ずっと、隣同士。",id:"Ufufu, iya ya. Selamanya berdampingan.",expr:"cheerful",voice:"ufufu",goto:"pw8"},
 {label:"pw7b",name:"比企谷さん",jp:"いいよ。雨宿りじゃなくて、家族でね。",id:"Boleh. Bukan berteduh, tapi sebagai keluarga ya.",expr:"lembut",voice:"ii-yo",goto:"pw8"},
 {label:"pw7c",name:"比企谷さん",jp:"えへへ。……指、ぎゅってしたね。",id:"Ehehe. …dia menggenggam jarimu erat-erat ya.",expr:"malu",voice:"ehehe",fx:"heartbeat",goto:"pw8"},
 {label:"pw8",jp:"帰り際、彼女はベビーカーを押しながら、カフェの店員に小さく手を振った。",id:"Saat pulang, sambil mendorong kereta bayi, dia melambai kecil ke pegawai kafe.",expr:"melambai"},
 {jp:"雨宿りのカフェが、家族の場所になっていた。",id:"Kafe tempat berteduh menjadi tempat keluarga.",hideSprite:true},
 {name:"比企谷さん",jp:"じゃあ、帰ろ？　おうちで、ただいまとおかえり、言い合おう。",id:"Kalau begitu pulang yuk? Di rumah kita saling bilang aku pulang dan selamat pulang.",expr:"lembut",voice:"tadaima"},
 {eyecatch:"翌日の夜",eyecatchId:"Malam Berikutnya — Epilog",bg:"ruangMakan",amb:"rumahJam",bgm:"epilog",jp:"翌日の夜、仕事から帰ると食卓には私と妻の席があった。赤ちゃんは隣のベビーベッドで眠っていた。",id:"Malam berikutnya, saat pulang kerja, di meja makan ada tempat untukku dan istriku. Bayi kami tidur di boks bayi di sebelah kami.",expr:"celemek-lembut"},
 {name:"比企谷さん",jp:"おかえり。今日も、隣にいてくれてありがとう。",id:"Selamat pulang. Makasih hari ini juga sudah di sebelahku.",expr:"celemek-lembut",voice:"okaeri"},
 {jp:"「ただいま。……隣、座ってもいい？」",id:"“Aku pulang. …boleh duduk di sebelah?”"},
 {name:"比企谷さん",jp:"ふふ、ずっと空けてあるよ。あなたの席。",id:"Hehe, selalu kukosongkan loh. Kursimu.",voice:"fufu",fx:"warm",expr:"celemek-lembut"},
 {amb:"hujan",jp:"雨の音が遠くで聞こえた。でも、この家はもう静かではなかった。",id:"Suara hujan terdengar dari jauh. Tapi rumah ini sudah nggak sepi lagi.",hideSprite:true},
 {jp:"赤ちゃんの寝息が、部屋を温かくしていた。",id:"Napas tidur bayi menghangatkan ruangan.",hideSprite:true},
 {name:"比企谷さん",jp:"ふふ、今日もお疲れさま。……おやすみなさい。",id:"Hehe, makasih sudah berjuang hari ini. …selamat tidur.",expr:"celemek-lembut",voice:"otsukaresama"},
 {jp:"「おやすみなさい。明日も、隣で」",id:"“Selamat tidur. Besok juga, di sebelahmu.”"},
 {jp:"隣の席は、もう一生分、空けてあった。",id:"Kursi sebelah sudah dikosongkan untuk seumur hidup.",hideSprite:true},
 {end:true},
 {label:"routeMama",bg:"kafeHujan",amb:"hujan",bgm:"dirawat",eyecatch:"おかえり",eyecatchId:"Rute Mama — Selamat Pulang",jp:"彼女はプリンの紙袋をテーブルの上に置き、私の顔をじっと見た。",id:"Dia meletakkan kantong kertas berisi puding di atas meja dan menatap wajahku.",cg:"mamaPuding",hideSprite:true},
 {name:"由比ヶ浜さん",jp:"今日も疲れてるね。ここでは、頑張らなくていいよ。",id:"Hari ini juga capek ya. Di sini nggak usah berusaha keras.",cg:"mamaPuding",hideSprite:true,voice:"yoshi-yoshi"},
 {jp:"その言葉に、肩の力が抜けた。帰る場所は、家だけではなかった。",id:"Mendengar itu, bahuku rileks. Tempat pulang ternyata bukan cuma rumah.",hideSprite:true},
 {jp:"頑張らなくていい、と言われたのは久しぶりだった。",id:"Sudah lama nggak ada yang bilang nggak usah berusaha keras.",hideSprite:true},
 {jp:"「……ありがとうございます。少し、座ります」",id:"“…makasih. Aku duduk sebentar.”"},
 {name:"由比ヶ浜さん",jp:"ふふ、いい子。プリンも食べてね。",id:"Hehe, anak baik. Pudingnya makan juga ya.",expr:"lembut",voice:"ii-ko"},
 {name:"由比ヶ浜さん",jp:"ねえ、明日も来てね。がんばってね。プリン、作っておくから。",id:"Hei, besok datang lagi ya. Semangat ya. Puding kubuatkan.",expr:"cheerful",voice:"ganbatte"},
 {jp:"彼女は先に店を出た。明日が、少しだけ楽しみになった。",id:"Dia keluar kafe lebih dulu. Aku jadi sedikit menantikan besok.",hideSprite:true},
 {jp:"明日来る理由が、もうできていた。",id:"Alasan datang besok sudah ada.",hideSprite:true},
 {eyecatch:"翌日",eyecatchId:"Keesokan Harinya",bg:"kafeHujan",amb:"hujan",bgm:"dirawat",jp:"翌日の夕方、カフェのドアを開けた瞬間、視界が揺れた。",id:"Sore hari berikutnya, saat membuka pintu kafe, pandanganku goyah.",hideSprite:true},
 {jp:"椅子に手をついたら、彼女が駆け寄ってきた。",id:"Saat berpegangan pada kursi, dia berlari menghampiri.",expr:"kaget",fx:"shake-soft"},
 {name:"由比ヶ浜さん",jp:"比企谷くん！　大丈夫？　顔、真っ青だよ。",id:"Hikigaya-kun! Nggak apa-apa? Wajahmu pucat banget.",expr:"khawatir",voice:"daijoubu"},
 {choice:[
   {jp:"「正直、限界かもしれません」",id:"“Jujur, mungkin aku sudah sampai batas.”",fx:{open:2,trust:1},goto:"m1a"},
   {jp:"「大丈夫です。少し座れば」",id:"“Nggak apa-apa. Duduk sebentar saja.”",fx:{open:-1},goto:"m1b"},
   {jp:"「プリン食べたら治ります」",id:"“Makan puding pasti sembuh.”",fx:{love:1,open:1},goto:"m1c"}]},
 {label:"m1a",name:"由比ヶ浜さん",jp:"そうなんだ。じゃあ今日は、私の言うことを聞いてね。",id:"Begitu ya. Kalau begitu hari ini dengarkan aku ya.",expr:"lembut",goto:"m2",voice:"sou-nanda"},
 {label:"m1b",name:"由比ヶ浜さん",jp:"ダメ。その「大丈夫」は、今日は禁止。",id:"Nggak boleh. “Nggak apa-apa” itu hari ini dilarang.",expr:"khawatir",goto:"m2"},
 {label:"m1c",name:"由比ヶ浜さん",jp:"もう、プリンは後。まず座って、水飲んで。",id:"Aduh, puding belakangan. Duduk dulu, minum air.",expr:"ara-ara",goto:"m2",voice:"mou"},
 {label:"m2",jp:"彼女はタクシーを呼んだ。私の家は遠くて、一人にしておけないからと、自分のマンションへ連れて行った。",id:"Dia memanggil taksi. Katanya rumahku jauh dan aku nggak boleh ditinggal sendiri, jadi dia membawaku ke apartemennya.",hideSprite:true,bg:"jalanStasiun"},
 {jp:"エレベーターの中でも、彼女は私の袖を掴んでいた。",id:"Di dalam lift pun, dia memegang lengan bajuku.",hideSprite:true},
 {bg:"ruangSantai",amb:"rumahJam",bgm:"dirawat",jp:"ソファに横になると、天井がゆっくり回っていた。",id:"Saat berbaring di sofa, langit-langit berputar pelan.",hideSprite:true},
 {name:"由比ヶ浜さん",jp:"大丈夫、ここにいるからね。ゆっくりして。",id:"Nggak apa-apa, aku di sini. Santai saja.",expr:"khawatir",voice:"soba-ni-iru"},
 {jp:"ソファの柔らかさに、力が抜けていった。",id:"Empuknya sofa membuat badanku lemas.",hideSprite:true},
 {jp:"彼女は桃色のエプロンを着けて、お粥を運んできた。",id:"Dia memakai celemek peach dan membawakan bubur.",expr:"celemek-lembut"},
 {name:"由比ヶ浜さん",jp:"はい、お粥。今日は強くなくていいよ。",id:"Nih, bubur. Hari ini nggak usah kuat-kuat.",expr:"celemek-lembut",cg:"dirawatBubur",hideSprite:true,voice:"ii-yo"},
 {jp:"一口食べたら、涙が出そうになった。疲れのせいにした。",id:"Baru sesuap, rasanya mau menangis. Kuanggap saja karena capek.",expr:"celemek-malu"},
 {choice:[
   {jp:"「ありがとう。……本当に、助かります」",id:"“Makasih. …benar-benar terbantu.”",fx:{open:2,trust:1},goto:"m3a"},
   {jp:"「迷惑かけて、すみません」",id:"“Maaf sudah merepotkan.”",fx:{trust:1},goto:"m3b"},
   {jp:"「もう少し、ここにいていいですか」",id:"“Boleh tinggal di sini sebentar lagi?”",fx:{open:2,love:1},goto:"m3c"}]},
 {label:"m3a",name:"由比ヶ浜さん",jp:"いいの。助け合うのは、順番だから。",id:"Nggak apa-apa. Saling membantu itu gantian.",expr:"celemek-lembut",goto:"m4"},
 {label:"m3b",name:"由比ヶ浜さん",jp:"迷惑じゃないよ。……頼ってくれて、ありがとう。おやすみ、比企谷くん。",id:"Nggak merepotkan kok. …makasih ya, sudah mau mengandalkanku. Selamat tidur, Hikigaya-kun.",expr:"celemek-lembut",goto:"m4",voice:"oyasumi"},
 {label:"m3c",name:"由比ヶ浜さん",jp:"いいよ。今日は、ここがあなたの帰る場所。",id:"Boleh. Hari ini, ini tempat pulangmu.",expr:"celemek-malu",voice:"ii-yo",fx:"warm",goto:"m4"},
 {label:"m4",jp:"毛布をかけてもらい、私はそのまま眠ってしまった。",id:"Diselimuti, aku tertidur begitu saja.",hideSprite:true},
 {jp:"眠る前に聞いた声が、夢の中まで残っていた。",id:"Suara yang kudengar sebelum tidur tertinggal sampai mimpi.",hideSprite:true},
 {jp:"翌朝、目覚めたらテーブルに朝ごはんと置き手紙があった。",id:"Pagi berikutnya, saat bangun ada sarapan dan catatan di meja.",hideSprite:true,bg:"dapur",amb:"rumahJam"},
 {quote:true,jp:"「おはよう。買い物に行ってくるね。無理しないで、ゆっくり帰ってね。ドアはオートロックだよ」",id:"“Selamat pagi. Aku pergi belanja dulu ya. Jangan memaksakan diri, pulang pelan-pelan. Pintunya auto-lock kok.”",hideSprite:true},
 {jp:"私は食器を洗ってから、ドアをそっと閉めて出た。",id:"Aku mencuci peralatan makan, lalu keluar sambil menutup pintu pelan-pelan.",hideSprite:true},
 {eyecatch:"一週間後",eyecatchId:"Satu Minggu Kemudian",bg:"ldkSiang",amb:"rumahJam",bgm:"apartemen",jp:"一週間後、彼女の家へ行くと、玄関に私専用のスリッパが並んでいた。",id:"Satu minggu kemudian, saat datang ke rumahnya, di pintu masuk sudah berjajar sandal khusus untukku.",cg:"sandalMama",hideSprite:true},
 {name:"由比ヶ浜さん",jp:"おかえり。今日も疲れたでしょ。",id:"Selamat pulang. Hari ini capek lagi kan.",expr:"lembut",voice:"okaeri"},
 {jp:"スリッパひとつで、帰る場所が増えるなんて。",id:"Cuma sepasang sandal, tapi rasanya seperti diterima di rumah ini."},
 {jp:"玄関の隅に並んだスリッパが、少し眩しかった。",id:"Sandal yang berjajar di sudut pintu itu membuatku terharu.",cg:"sandalMama",hideSprite:true},
 {name:"由比ヶ浜さん",jp:"それ、比企谷くん用。毎回出すの、大変でしょ。",id:"Itu khusus buatmu. Repot kan kalau harus kukeluarkan tiap kali kamu datang.",expr:"cheerful"},
 {jp:"「ありがとうございます。……大事に履きます」",id:"“Makasih. …akan kupakai baik-baik.”"},
 {name:"由比ヶ浜さん",jp:"あらあら、履くものだよ。大事にしなくていいから。",id:"Ara ara, itu buat dipakai. Nggak usah dijaga berlebihan.",expr:"malu",voice:"ara-ara"},
 {jp:"その日、彼女に頼まれて切れた電球を替え、帰りに重い買い物袋を一緒に運んだ。",id:"Hari itu, atas permintaannya kuganti lampu yang mati, lalu kami membawa pulang kantong belanja yang berat bersama.",expr:"lembut"},
 {name:"由比ヶ浜さん",jp:"ありがとう。……私ね、人に頼るの苦手だったの。",id:"Makasih. …aku ini dulu nggak pandai mengandalkan orang.",expr:"malu",voice:"arigatou"},
 {choice:[
   {jp:"「頼ってください。順番ですから」",id:"“Andalkan aku saja. Kan gantian.”",fx:{trust:1,open:1},goto:"m5a"},
   {jp:"「重いものは、全部任せてください」",id:"“Yang berat-berat, serahkan semua padaku.”",fx:{love:1,trust:1},goto:"m5b"},
   {jp:"「その代わり、プリンください」",id:"“Sebagai gantinya, minta puding ya.”",fx:{love:1},goto:"m5c"}]},
 {label:"m5a",name:"由比ヶ浜さん",jp:"順番ね。……じゃあ、次は私の番。",id:"Gantian ya. …kalau begitu berikutnya giliranku.",expr:"lembut",goto:"m6"},
 {label:"m5b",name:"由比ヶ浜さん",jp:"えへへ、頼もしい。……じゃあ、甘えちゃう。",id:"Ehehe, bisa diandalkan. …kalau begitu aku manja ya.",expr:"malu",voice:"ehehe",goto:"m6"},
 {label:"m5c",name:"由比ヶ浜さん",jp:"もう、ちゃっかりしてる。……冷蔵庫にあるよ。",id:"Kamu ini, bisa aja memanfaatkan kesempatan. …ada di kulkas loh.",expr:"teasing",goto:"m6",voice:"mou"},
 {label:"m6",jp:"帰り際、彼女は玄関で小さく手を振った。",id:"Saat pulang, dia melambai kecil di pintu masuk.",expr:"melambai"},
 {name:"由比ヶ浜さん",jp:"じゃあね。疲れたら、また帰ってきてね。",id:"Sampai jumpa. Kalau capek, pulang ke sini lagi ya.",expr:"cheerful",voice:"mata-ne"},
 {jp:"その言葉が、背中をそっと押してくれた。",id:"Kata-kata itu terasa menyemangatiku pelan-pelan.",hideSprite:true},
 {jp:"「帰ってきて」という言葉が、家までの道を短くした。",id:"Kata “pulang ke sini” membuat jalan ke rumah terasa lebih pendek.",hideSprite:true},
 {eyecatch:"一か月後",eyecatchId:"Satu Bulan Kemudian",bg:"kafeHujan",amb:"hujan",bgm:"rainy",jp:"一か月後、会社から転勤の話が出た。遠くの支社だった。",id:"Satu bulan kemudian, muncul kabar soal mutasi kerja. Ke cabang yang jauh.",hideSprite:true},
 {jp:"カフェの隣の席で、その話を切り出すのに時間がかかった。",id:"Duduk di sebelahnya di kafe, butuh waktu bagiku untuk membuka pembicaraan itu.",expr:"khawatir"},
 {jp:"「……転勤の話が出たんです。遠くの支社へ」",id:"“…ada kabar mutasi. Ke cabang yang jauh.”",expr:"khawatir"},
 {name:"由比ヶ浜さん",jp:"……まあ、いい話なんでしょ？　行っておいで。",id:"…yah, itu kesempatan bagus kan? Pergilah.",expr:"sedih",voice:"maa"},
 {jp:"彼女は笑っていた。でも、カップを持つ手が少し震えていた。",id:"Dia tersenyum. Tapi tangannya yang memegang cangkir sedikit gemetar.",expr:"sedih"},
 {jp:"笑顔の裏の寂しさに、気づいてしまった。",id:"Aku menyadari kesepian di balik senyumnya."},
 {jp:"この席を離れる理由を、探すのをやめた。",id:"Aku berhenti mencari alasan untuk meninggalkan kursi ini."},
 {choice:[
   {jp:"「正直、離れたくないんです。ここが帰る場所で」",id:"“Jujur, aku nggak mau pergi jauh. Di sini tempat pulangku.”",fx:{open:2,trust:1},goto:"m7a"},
   {jp:"「まだ決めてません。相談したくて」",id:"“Belum kuputuskan. Aku ingin konsultasi.”",fx:{trust:1,open:1},goto:"m7b"},
   {jp:"「行くなら、プリン送ってください」",id:"“Kalau pergi, kirim puding ya.”",fx:{love:1},goto:"m7c"}]},
 {label:"m7a",name:"由比ヶ浜さん",jp:"……本当？　私のこと、考えてくれたんだ。",id:"…sungguh? Kamu memikirkanku ya.",expr:"malu",fx:"heartbeat",goto:"m8",voice:"honto"},
 {label:"m7b",name:"由比ヶ浜さん",jp:"うふふ、相談してくれて嬉しい。一緒に考えよ？",id:"Ufufu, senang kamu konsultasi. Kita pikirkan bareng yuk?",expr:"lembut",voice:"ufufu",goto:"m7b2"},
 {label:"m7c",name:"由比ヶ浜さん",jp:"もう、プリンじゃ足りないよ。……寂しくなる。",id:"Aduh, puding saja nggak cukup. …aku akan kesepian.",expr:"sedih",goto:"m8",voice:"mou-only"},
 {label:"m7b2",jp:"二人で話し合ううちに、答えは決まっていた。離れたくない。それだけだった。",id:"Selagi kami membicarakannya berdua, jawabannya sudah jelas. Aku nggak mau pergi jauh. Cuma itu.",hideSprite:true,goto:"m8"},
 {label:"m8",jp:"結局、私は転勤を断ることにした。出世は少し遅れる。それでも、帰る場所を選んだ。",id:"Akhirnya kuputuskan menolak mutasi itu. Promosiku akan sedikit tertunda. Meski begitu, kupilih tempat untuk pulang.",expr:"lembut"},
 {name:"由比ヶ浜さん",jp:"よかった。……本当に、よかった。",id:"Syukurlah. …benar-benar syukurlah.",cg:"mamaMutasi",hideSprite:true},
 {jp:"彼女の肩の力が、目に見えて抜けた。",id:"Bahunya terlihat jelas rileks.",expr:"lembut"},
 {name:"由比ヶ浜さん",jp:"じゃあ、今日はお祝い。うちで夕ごはん、食べよ？",id:"Kalau begitu hari ini perayaan. Makan malam di rumahku yuk?",expr:"cheerful"},
 {jp:"二人で店を出て、帰りに買い物をしてから、彼女の家へ向かった。",id:"Kami keluar kafe berdua, belanja di jalan pulang, lalu menuju rumahnya.",hideSprite:true,bg:"jalanStasiun"},
 {eyecatch:"その夜",eyecatchId:"Malam Itu — Perayaan",bg:"ruangMakan",amb:"rumahJam",bgm:"apartemen",jp:"その夜、食卓には二人分の夕ごはんが並んでいた。",id:"Malam itu, di meja makan tersaji makan malam untuk dua orang.",expr:"celemek-lembut",cg:"mamaMutasi",hideSprite:true},
 {name:"由比ヶ浜さん",jp:"ねえ、比企谷くん。これ、合鍵。",id:"Hei, Hikigaya-kun. Ini kunci cadangan.",expr:"celemek-malu",voice:"nee-hikigaya"},
 {jp:"小さな鍵が、テーブルの上で光っていた。",id:"Kunci kecil itu berkilau di atas meja.",cg:"keluarga",hideSprite:true},
 {jp:"鍵ひとつが、こんなに重いなんて。",id:"Kunci sekecil itu terasa berat sekali."},
 {name:"由比ヶ浜さん",jp:"ねえ、受け取ってくれる？　……無理しなくていいよ。",id:"Hei, mau menerimanya? …nggak usah memaksakan diri.",expr:"celemek-malu",voice:"nee-nee"},
 {jp:"迷う理由は、もうなかった。",id:"Sudah nggak ada alasan untuk ragu."},
 {name:"由比ヶ浜さん",jp:"恋人とか、そういうのじゃないけどね。家族みたいに、帰ってきていい場所にしたいの。",id:"Ini bukan berarti kita pacaran ya. Aku ingin ini jadi tempat yang boleh kamu pulangi, seperti keluarga.",expr:"celemek-lembut",voice:"vo-mama"},
 {choice:[
   {jp:"「ありがとう。家族として、大事にします」",id:"“Makasih. Sebagai keluarga, akan kujaga baik-baik.”",fx:{trust:2,open:1},goto:"m9a"},
   {jp:"「疲れた日は、必ず帰ってきます」",id:"“Di hari capek, aku pasti pulang ke sini.”",fx:{open:2},goto:"m9b"},
   {jp:"「じゃあ、ただいまって言っていいですか」",id:"“Kalau begitu boleh bilang aku pulang?”",fx:{love:1,open:1},goto:"m9c"}]},
 {label:"m9a",name:"由比ヶ浜さん",jp:"ふふ、よろしくね。……おかえり、比企谷くん。",id:"Hehe, iya, mohon ya. …selamat pulang, Hikigaya-kun.",expr:"celemek-malu",voice:"okaeri",fx:"warm",goto:"m10"},
 {label:"m9b",name:"由比ヶ浜さん",jp:"うん、待ってる。……ただいまって、言ってね。お粥でも、プリンでも作るから。",id:"Iya, kutunggu. …bilang aku pulang ya. Bubur atau puding akan kubuatkan.",expr:"celemek-cheerful",goto:"m10",voice:"un-un"},
 {label:"m9c",name:"由比ヶ浜さん",jp:"いいよ。……おかえり。",id:"Boleh. …selamat pulang.",expr:"celemek-lembut",voice:"okaeri",fx:"heartbeat",goto:"m10"},
 {label:"m10",jp:"その夜、帰り道で鍵の重さを確かめた。小さいのに、重かった。",id:"Malam itu di jalan pulang kurasakan berat kunci itu. Kecil, tapi berat.",hideSprite:true},
 {jp:"ポケットの中で、鍵が小さく鳴った。",id:"Di saku, kunci itu berbunyi kecil.",hideSprite:true,sfx:"synth:key"},
 {jp:"帰る場所の音がした。",id:"Bunyi kecil itu menandakan ada tempat untuk pulang.",hideSprite:true},
 {eyecatch:"数週間後",eyecatchId:"Beberapa Minggu Kemudian — Hari Biasa",bg:"kafeCerah",amb:"kafeRamai",bgm:"cerah",jp:"数週間後、晴れた日のカフェ。隣の席で彼女がメニューを開いていた。",id:"Beberapa minggu kemudian, kafe di hari cerah. Di kursi sebelah dia membuka menu.",cg:"mamaTraktir",hideSprite:true},
 {name:"由比ヶ浜さん",jp:"ねえ、今日は私がごちそうする日。反論は禁止なのよ。",id:"Hei, hari ini aku yang traktir. Dilarang protes ya.",cg:"mamaTraktir",hideSprite:true,voice:"nee"},
 {jp:"家族みたいな関係にも、順番があった。今日は彼女の番らしい。",id:"Hubungan seperti keluarga pun ada gilirannya. Hari ini sepertinya gilirannya.",expr:"lembut"},
 {name:"由比ヶ浜さん",jp:"ふふ、今日は甘えてね。順番だから。",id:"Hehe, hari ini manja saja. Karena gantian.",expr:"cheerful",voice:"fufu"},
 {jp:"甘えるのが、少しだけ上手くなった気がした。",id:"Aku merasa jadi sedikit lebih bisa bermanja."},
 {choice:[
   {jp:"「じゃあ、遠慮なくほうじ茶を」",id:"“Kalau begitu tanpa sungkan, hojicha ya.”",fx:{open:1,trust:1},goto:"mx1a"},
   {jp:"「次は私が払いますからね」",id:"“Berikutnya aku yang bayar ya.”",fx:{trust:1},goto:"mx1b"},
   {jp:"「プリンも付けていいですか」",id:"“Boleh tambah puding juga?”",fx:{love:1,open:1},goto:"mx1c"}]},
 {label:"mx1a",name:"由比ヶ浜さん",jp:"ふふ、素直でいい子。温かいの、二つね。",id:"Hehe, penurut yang baik. Hojicha hangatnya dua ya.",expr:"cheerful",voice:"ii-ko",goto:"mx2"},
 {label:"mx1b",name:"由比ヶ浜さん",jp:"うん、順番ね。約束だよ。",id:"Iya, gantian ya. Janji loh.",expr:"lembut",goto:"mx1b2",voice:"un"},
 {label:"mx1c",name:"由比ヶ浜さん",jp:"もう、ちゃっかり。……いいよ、半分こね。",id:"Kamu ini bisa aja. …boleh, bagi dua ya.",expr:"ara-ara",goto:"mx1c2",voice:"ii-yo"},
 {label:"mx1b2",jp:"彼女は温かいほうじ茶を二つ頼んだ。今日は彼女の番だった。",id:"Dia memesan dua hojicha hangat. Hari ini gilirannya yang mentraktir.",hideSprite:true,goto:"mx2"},
 {label:"mx1c2",jp:"ほうじ茶と、半分このプリン。甘いものが、今日のご褒美だった。",id:"Hojicha dan puding bagi dua. Yang manis-manis jadi hadiah hari ini.",hideSprite:true,goto:"mx2"},
 {label:"mx2",amb:"kereta",jp:"夕方、店を出ると空が橙色だった。駅まで、ゆっくり歩いた。",id:"Sore hari, saat keluar kafe langit berwarna oranye. Kami berjalan pelan ke stasiun.",hideSprite:true,bg:"stasiunSenja"},
 {name:"由比ヶ浜さん",jp:"ねえ、今日は楽しかったね。……また来ようね。",id:"Hei, hari ini menyenangkan ya. …datang lagi yuk.",expr:"lembut",voice:"mata-ne"},
 {jp:"夕日の道が、帰る場所へ続いている気がした。",id:"Jalan di cahaya sore itu terasa mengarah ke tempat pulang.",hideSprite:true},
 {name:"由比ヶ浜さん",jp:"じゃあね。明日は雨らしいから、傘忘れないでね。",id:"Sampai jumpa. Besok sepertinya hujan, jangan lupa payung ya.",expr:"melambai",voice:"mata-ne"},
 {jp:"改札を抜けて振り返ると、彼女はまだ小さく手を振っていた。",id:"Setelah melewati gerbang tiket dan menoleh, dia masih melambai kecil.",hideSprite:true},
 {eyecatch:"翌週の土曜日",eyecatchId:"Sabtu Minggu Berikutnya — Belanja Bareng",bg:"deptStore",amb:"deptStoreAmb",bgm:"cerah",jp:"翌週の土曜日、デパートの食品売り場。彼女が買い物リストを読み上げていた。",id:"Sabtu minggu berikutnya, bagian makanan department store. Dia membacakan daftar belanja.",cg:"mamaBelanja",hideSprite:true},
 {name:"由比ヶ浜さん",jp:"卵と牛乳と……あ、プリンの材料も。誰かさんが好きだからね。",id:"Telur, susu, dan… ah, bahan puding juga. Soalnya ada yang suka.",cg:"mamaBelanja",hideSprite:true},
 {jp:"私はカートを押しながら、重い米袋を下の段に載せた。",id:"Sambil mendorong troli, kuletakkan karung beras berat di rak bawah.",expr:"lembut"},
 {name:"由比ヶ浜さん",jp:"ふふ、頼もしいね。……ありがとう。",id:"Hehe, bisa diandalkan ya. …makasih.",expr:"lembut",voice:"fufu"},
 {jp:"買い物リストの文字に、生活の音が聞こえた気がした。",id:"Daftar belanja itu terasa seperti keseharian yang hidup."},
 {name:"由比ヶ浜さん",jp:"ありがとう。重いもの担当、助かる。",id:"Makasih sudah jadi penanggung jawab barang berat.",expr:"cheerful",voice:"arigatou"},
 {choice:[
   {jp:"「夕ごはんの献立、決めました？」",id:"“Menu makan malamnya sudah ditentukan?”",fx:{open:1},goto:"mx3a"},
   {jp:"「娘さんにも、何か送りますか」",id:"“Mau kirim sesuatu buat anakmu juga?”",fx:{trust:1,open:1},goto:"mx3b"},
   {jp:"「試食、並んでますよ」",id:"“Ada sampel makanan tuh.”",fx:{love:1},goto:"mx3c"}]},
 {label:"mx3a",name:"由比ヶ浜さん",jp:"あら、肉じゃがにしよっか。じゃがいもとお肉、買って帰ろ。甘めに作るね。",id:"Ara, nikujaga saja yuk. Kita beli kentang dan daging buat dibawa pulang. Kubuat agak manis ya.",expr:"lembut",goto:"mx4",voice:"ara"},
 {label:"mx3b",name:"由比ヶ浜さん",jp:"あら、優しい。……じゃあ、お菓子を少し。娘の結衣、喜ぶと思う。",id:"Ara, baiknya. …kalau begitu sedikit camilan. Anakku Yui pasti senang.",expr:"malu",goto:"mx4",voice:"ara-ara"},
 {label:"mx3c",name:"由比ヶ浜さん",jp:"じゃあ半分こ。……おいしいね、これ。",id:"Kalau begitu bagi dua. …enak ya ini.",expr:"cheerful",goto:"mx4"},
 {label:"mx4",amb:"jangkrik",jp:"帰り道、買い物袋を二つに分けて持った。彼女の歩幅に合わせると、道が短く感じた。",id:"Di jalan pulang, kantong belanja kami bagi dua. Menyesuaikan langkahnya membuat jalan terasa pendek.",hideSprite:true,bg:"jalanStasiun"},
 {name:"由比ヶ浜さん",jp:"ねえ、重くない？　半分、持とうか。",id:"Hei, nggak berat? Separuh kubawakan?",expr:"lembut",voice:"nee-nee"},
 {jp:"「大丈夫です。順番ですから」",id:"“Nggak apa-apa. Karena gantian.”"},
 {name:"由比ヶ浜さん",jp:"えへへ。……じゃあ、夕ごはんは私の番ね。",id:"Ehehe. …kalau begitu, makan malam giliranku ya.",expr:"cheerful",voice:"ehehe"},
 {name:"由比ヶ浜さん",jp:"今日はありがとう。夕ごはん、楽しみにしててね。",id:"Makasih hari ini. Nantikan makan malamnya ya.",expr:"melambai",voice:"arigatou"},
 {jp:"その夜の夕ごはんは、約束どおり彼女の番だった。温かくて、少し甘かった。",id:"Makan malam itu, sesuai janji, gilirannya. Hangat dan agak manis.",hideSprite:true},
 {jp:"食後、彼女のマンションを出て、私は駅へ向かった。",id:"Setelah makan, aku keluar dari apartemennya dan menuju stasiun.",hideSprite:true},
 {eyecatch:"数日後",eyecatchId:"Beberapa Hari Kemudian — Ulang Tahun Kecil",bg:"ruangMakan",amb:"rumahJam",bgm:"apartemen",jp:"数日後の夕方、ノックしてから合鍵でドアを開けると、食卓に小さなケーキがあった。",id:"Sore beberapa hari kemudian, setelah mengetuk lalu membuka pintu dengan kunci cadangan, di meja makan ada kue kecil.",expr:"celemek-malu",sfx:"synth:key"},
 {name:"由比ヶ浜さん",jp:"……あ、見つかっちゃった。今日、私の誕生日なの。内緒にしてたのに。",id:"…ah, ketahuan. Hari ini ulang tahunku. Padahal kurahasiakan.",expr:"celemek-malu",voice:"eh"},
 {jp:"一人で祝うつもりだったらしい。ろうそくには、まだ火がついていなかった。",id:"Sepertinya dia berniat merayakan sendiri. Lilinnya belum dinyalakan.",expr:"celemek-lembut"},
 {jp:"小さなケーキが、食卓で寂しそうだった。",id:"Kue kecil itu terlihat kesepian di meja makan."},
 {name:"由比ヶ浜さん",jp:"ごめんね、内緒にしてて。……驚いた？",id:"Maaf ya, kurahasiakan. …kaget?",expr:"celemek-malu",voice:"gomenne"},
 {jp:"「驚きました。でも、来てよかったです」",id:"“Kaget. Tapi syukurlah aku datang.”"},
 {choice:[
   {jp:"「おめでとうございます。一緒に祝いましょう」",id:"“Selamat ulang tahun. Rayakan bareng yuk.”",fx:{trust:1,open:1},goto:"mx5a"},
   {jp:"「来年は、最初から教えてください」",id:"“Tahun depan beritahu dari awal ya.”",fx:{open:1},goto:"mx5b"},
   {jp:"「プレゼントは、プリンでいいですか」",id:"“Hadiahnya puding boleh?”",fx:{love:1},goto:"mx5c"}]},
 {label:"mx5a",name:"由比ヶ浜さん",jp:"あら、ありがとう。……じゃあ、ろうそく、つけて？",id:"Ara, makasih. …kalau begitu nyalakan lilinnya ya?",expr:"celemek-cheerful",voice:"ara",fx:"warm",goto:"mx6"},
 {label:"mx5b",name:"由比ヶ浜さん",jp:"うん、約束。……来年も、ここにいてね。",id:"Iya, janji. …tahun depan juga di sini ya.",expr:"celemek-malu",fx:"heartbeat",goto:"mx6",voice:"un-un"},
 {label:"mx5c",name:"由比ヶ浜さん",jp:"もう、逆でしょ。……でも、嬉しい。",id:"Aduh, kebalik kan. …tapi aku senang.",expr:"celemek-teasing",goto:"mx6",voice:"ehehe"},
 {label:"mx6",jp:"ろうそくに火をつけて、二人で吹き消した。小さな拍手が、部屋に響いた。",id:"Setelah menyalakan lilin, kami meniupnya berdua. Tepuk tangan kecil bergema di kamar.",cg:"ultahMama",hideSprite:true,fx:"sparkle",sfx:"synth:clap"},
 {name:"由比ヶ浜さん",jp:"やった。……願いごと、しちゃった。",id:"Berhasil. …aku sudah membuat permohonan.",expr:"celemek-malu",voice:"yatta"},
 {jp:"願いごとの内容は、聞かなかった。",id:"Isi permohonannya nggak kutanyakan."},
 {name:"由比ヶ浜さん",jp:"ねえ、二人で写真撮ろ？　結衣に送るの。あの子、きっと分かるから。家族みたいだって。",id:"Hei, foto berdua yuk? Buat dikirim ke Yui. Dia pasti paham kok. Kalau kita sudah seperti keluarga.",expr:"celemek-lembut",voice:"nee"},
 {jp:"食卓のケーキと、二人の笑顔が写真に収まった。",id:"Kue di meja makan dan senyum kami berdua masuk ke foto.",hideSprite:true},
 {jp:"写真を送ると、結衣からすぐ返事が来た。「ママ、よかったね」",id:"Saat foto dikirim, Yui langsung membalas. “Mama, syukurlah ya.”",hideSprite:true,quote:true,sfx:"synth:message"},
 {jp:"帰り際、彼女は玄関でケーキの残りを包んで渡してくれた。",id:"Saat pulang, di pintu masuk dia membungkus sisa kue dan memberikannya padaku.",expr:"celemek-melambai"},
 {name:"由比ヶ浜さん",jp:"じゃあね。今日は、ありがとう。……いい誕生日だった。",id:"Sampai jumpa. Makasih hari ini. …ulang tahun yang menyenangkan.",expr:"celemek-lembut",voice:"mata-ne"},
 {eyecatch:"年末",eyecatchId:"Akhir Tahun — Bersih-Bersih",bg:"ruangSantai",amb:"rumahJam",bgm:"apartemen",jp:"年末の休み、彼女の家で大掃除を手伝った。窓の外は、冬の晴れ空だった。",id:"Libur akhir tahun, aku membantu bersih-bersih besar di rumahnya. Di luar jendela langit musim dingin cerah.",expr:"celemek-lembut"},
 {name:"由比ヶ浜さん",jp:"高いところ、お願いしていい？　私、椅子に乗るのが怖くて。",id:"Bagian yang tinggi boleh minta tolong? Aku takut naik kursi.",expr:"celemek-malu",voice:"un"},
 {jp:"棚の上のほこりを払うと、古いアルバムが出てきた。",id:"Saat membersihkan debu di atas rak, album lama muncul.",hideSprite:true},
 {name:"由比ヶ浜さん",jp:"あら、結衣の小さい頃。……見て、この寝癖。",id:"Ara, Yui waktu kecil. …lihat, rambut bangun tidurnya ini.",cg:"albumMama",hideSprite:true,fx:"warm",voice:"ara"},
 {jp:"写真の中の家族は、みんな笑っていた。彼女の指が、そっと写真を撫でた。",id:"Keluarga di foto semuanya tersenyum. Jarinya mengusap foto itu pelan.",expr:"lembut"},
 {jp:"笑顔の写真ほど、寂しさが伝わることがある。",id:"Foto orang tersenyum kadang justru terasa lebih sepi."},
 {name:"由比ヶ浜さん",jp:"ふふ、懐かしいね。……この頃、にぎやかだったの。",id:"Hehe, nostalgia ya. …waktu itu ramai loh.",expr:"lembut",voice:"fufu"},
 {name:"由比ヶ浜さん",jp:"結衣はもう一人暮らしだからね。……たまに、寂しくなるの。声が聞きたいなって。",id:"Yui sudah tinggal sendiri sekarang. …kadang aku kesepian. Pengen dengar suaranya.",expr:"lembut"},
 {jp:"「じゃあ、今度三人でご飯しましょう。私が誘います」",id:"“Kalau begitu kapan-kapan makan bertiga yuk. Biar aku yang mengajak.”"},
 {name:"由比ヶ浜さん",jp:"ふふ、ありがとう。……あなたがいてくれて、助かってるよ。",id:"Hehe, makasih. …ada kamu di sini, aku terbantu.",expr:"malu",voice:"fufu",fx:"warm"},
 {jp:"その言葉を、年末に聞けてよかった。",id:"Syukurlah mendengarnya menjelang akhir tahun."},
 {choice:[
   {jp:"「いい写真ですね。大事な思い出ですね」",id:"“Foto yang bagus. Kenangan berharga ya.”",fx:{trust:1,open:1},goto:"mx7a"},
   {jp:"「今の写真も、増やしていきましょう」",id:"“Foto yang sekarang juga kita tambah yuk.”",fx:{open:2},goto:"mx7b"},
   {jp:"「掃除の続き、任せてください」",id:"“Kelanjutan bersih-bersihnya serahkan padaku.”",fx:{trust:1},goto:"mx7c"}]},
 {label:"mx7a",name:"由比ヶ浜さん",jp:"うん。……思い出は、増えていくものだね。",id:"Iya. …kenangan itu bertambah ya.",expr:"lembut",fx:"warm",goto:"mxBertiga",voice:"un-un"},
 {label:"mx7b",name:"由比ヶ浜さん",jp:"うふふ、じゃあ来年も写真撮ろ。約束ね。",id:"Ufufu, kalau begitu tahun depan foto lagi. Janji ya.",expr:"cheerful",voice:"ufufu",goto:"mxBertiga"},
 {label:"mx7c",name:"由比ヶ浜さん",jp:"えへへ、頼もしい。……じゃあ、私はお茶を淹れるね。",id:"Ehehe, bisa diandalkan. …kalau begitu aku seduh teh ya.",expr:"malu",voice:"ehehe",goto:"mxBertiga"},
 {label:"mxBertiga",eyecatch:"年末",eyecatchId:"Akhir Tahun — Makan Bertiga",bg:"ruangMakan",amb:"rumahJam",bgm:"apartemen",jp:"年末、結衣が帰省して三人で夕ごはんを食べた。彼女は娘の隣で、ずっと笑っていた。",id:"Akhir tahun, Yui pulang kampung dan kami makan malam bertiga. Di sebelah anaknya, dia tersenyum terus.",cg:"makanBertiga",hideSprite:true,fx:"warm"},
 {jp:"食卓は、いつもよりにぎやかだった。",id:"Meja makan lebih ramai dari biasanya.",hideSprite:true},
 {name:"由比ヶ浜さん",jp:"ふふ、今日はにぎやかだね。……嬉しいな。",id:"Hehe, hari ini ramai ya. …aku senang.",expr:"celemek-cheerful",voice:"fufu"},
 {jp:"「お邪魔してます。……いただきます」",id:"“Permisi, aku ikut makan. …selamat makan.”"},
 {name:"由比ヶ浜さん",jp:"えへへ、邪魔じゃないよ。家族みたいなものだもん。",id:"Ehehe, bukan gangguan. Sudah seperti keluarga kok.",expr:"celemek-malu",voice:"ehehe"},
 {jp:"帰り際、結衣が玄関で小さく手を振った。彼女は名残惜しそうに、その姿を見送った。",id:"Saat pulang, Yui melambai kecil di pintu masuk. Dia memandangi Yui pergi dengan berat hati.",expr:"celemek-melambai"},
 {name:"由比ヶ浜さん",jp:"……結衣、また来てくれるかな。",id:"…Yui mau datang lagi nggak ya.",expr:"celemek-lembut"},
 {jp:"見送る背中が、少しだけ寂しそうだった。",id:"Punggung yang mengantar terlihat sedikit kesepian."},
 {jp:"「また誘いましょう。三人で、ご飯を」",id:"“Ajak lagi yuk. Makan bertiga.”"},
 {name:"由比ヶ浜さん",jp:"ありがとう。……そうしようね。",id:"Makasih. …begitu yuk.",expr:"celemek-cheerful",voice:"arigatou"},
 {label:"mx8",eyecatch:"大晦日",eyecatchId:"Malam Tahun Baru — Soba",bg:"dapur",amb:"dapur",jp:"大晦日の夜、台所で年越しそばの出汁を温めた。彼女が味見の小皿を差し出した。",id:"Malam tahun baru, di dapur kami menghangatkan kaldu soba akhir tahun. Dia menyodorkan piring kecil untuk mencicipi.",cg:"mamaSoba",hideSprite:true},
 {name:"由比ヶ浜さん",jp:"はい、味見。……どう？　今年最後の味。",id:"Nih, cicipi. …gimana? Rasa terakhir tahun ini.",cg:"mamaSoba",hideSprite:true},
 {jp:"「おいしいです。来年も、食べに来ていいですか」",id:"“Enak. Tahun depan boleh datang makan lagi?”"},
 {name:"由比ヶ浜さん",jp:"いいよ。……来年も、帰ってきてね。",id:"Boleh. …tahun depan juga pulang ke sini ya.",expr:"celemek-lembut",voice:"ii-yo",fx:"warm"},
 {amb:"none",jp:"そばを食べ終えた帰り道、息が白く見えた。新しい年が、静かに近づいていた。",id:"Di jalan pulang setelah selesai makan soba, napas mengepul putih. Tahun baru mendekat dengan tenang.",hideSprite:true,bg:"jalanStasiun",bgm:"epilog"},
 {eyecatch:"春",eyecatchId:"Musim Semi — Kursi yang Sama",bg:"kafeCerah",amb:"kafeRamai",bgm:"cerah",jp:"春の午後、カフェの窓際の席。彼女は隣の席を空けて座っていた。",id:"Sore musim semi, kursi dekat jendela kafe. Dia duduk sambil mengosongkan kursi di sebelahnya.",expr:"lembut"},
 {name:"由比ヶ浜さん",jp:"ねえ、覚えてる？　最初に座った日、雨だったね。",id:"Hei, ingat nggak? Hari pertama duduk di sini, hujan ya.",expr:"lembut",voice:"nee-nee"},
 {jp:"「覚えてます。隣、座ってもいい？って」",id:"“Ingat. Kamu bilang boleh duduk di sebelah?”"},
 {name:"由比ヶ浜さん",jp:"ふふ。今は、座るのが当たり前になっちゃったね。",id:"Hehe. Sekarang duduk di sini jadi hal biasa ya.",cg:"kafeSemi",hideSprite:true,voice:"fufu",fx:"warm"},
 {jp:"当たり前の日常が、一番の贈り物だった。",id:"Hari-hari biasa seperti ini adalah hadiah terbaik.",hideSprite:true},
 {name:"由比ヶ浜さん",jp:"ねえ、春のカフェもいいね。……温かい。",id:"Hei, kafe musim semi juga enak ya. …hangat.",expr:"lembut",voice:"nee"},
 {jp:"窓の外の桜が、風に揺れていた。",id:"Sakura di luar jendela bergoyang kena angin."},
 {jp:"「来年の春も、ここで会いましょう」",id:"“Musim semi tahun depan, bertemu di sini lagi yuk.”"},
 {name:"由比ヶ浜さん",jp:"えへへ、約束だね。隣、空けておくから。",id:"Ehehe, janji ya. Kursi sebelah kukosongkan.",expr:"cheerful",voice:"ehehe"},
 {name:"由比ヶ浜さん",jp:"じゃあ、帰ろっか。今日は肉じゃがだよ。",id:"Kalau begitu pulang yuk. Hari ini nikujaga loh.",expr:"melambai"},
 {amb:"jangkrik",jp:"二人で店を出て、春の夕方の道を歩いた。帰る場所は、もう決まっていた。",id:"Kami keluar kafe berdua dan berjalan di jalan sore musim semi. Tempat pulangku sudah jelas.",hideSprite:true,bg:"jalanStasiun"},
 {eyecatch:"数日後",eyecatchId:"Beberapa Hari Kemudian — Giliran Merawat",bg:"kamar",amb:"rumahJam",bgm:"dirawat",jp:"数日後の夜、彼女から短い連絡が来た。「今日は先に寝るね」とだけ。",id:"Malam beberapa hari kemudian, datang pesan singkat darinya. Hanya “hari ini aku tidur duluan ya.”",hideSprite:true,sfx:"synth:message"},
 {jp:"いつもと違う短さだった。合鍵をポケットに入れて、彼女のマンションへ向かった。",id:"Pesan itu lebih singkat dari biasanya. Kumasukkan kunci cadangan ke saku, lalu menuju apartemennya.",hideSprite:true},
 {jp:"電車を降りてから、彼女のマンションまでの道が、やけに長く感じた。",id:"Setelah turun dari kereta, jalan ke apartemennya terasa sangat panjang.",hideSprite:true},
 {jp:"「大丈夫」と言わなかったことが、心配だった。",id:"Karena dia nggak bilang nggak apa-apa, aku khawatir.",hideSprite:true},
 {bg:"ruangSantai",amb:"rumahJam",jp:"インターホンを押しても返事がなく、合鍵でそっと開けると、部屋着の彼女がソファで横になっていた。顔が赤かった。",id:"Interkom nggak dijawab, jadi kubuka pelan dengan kunci cadangan. Dia yang memakai pakaian rumah berbaring di sofa, wajahnya merah.",cg:"mamaSakit",hideSprite:true,sfx:"synth:intercom"},
 {name:"由比ヶ浜さん",jp:"……あれ、比企谷くん。ごめんね、心配かけて。熱、少しあるみたい。",id:"…eh, Hikigaya-kun. Maaf ya membuatmu khawatir. Sepertinya aku agak demam.",expr:"roomwear-malu",voice:"gomenne"},
 {choice:[
   {jp:"「今日は私の言うことを聞いてください」",id:"“Hari ini dengarkan aku ya.”",fx:{trust:1,open:1},goto:"mc1a"},
   {jp:"「お粥を作ります。横になってて」",id:"“Kubuatkan bubur. Berbaring saja.”",fx:{love:1,trust:1},goto:"mc1b"},
   {jp:"「大丈夫って言ったら、禁止ですよ」",id:"“Kalau bilang nggak apa-apa, dilarang loh.”",fx:{open:1},goto:"mc1c"}]},
 {label:"mc1a",name:"由比ヶ浜さん",jp:"ふふ、順番だね。……じゃあ、任せてね。",id:"Hehe, gantian ya. …kalau begitu kuserahkan padamu ya.",expr:"roomwear-lembut",voice:"makasete",goto:"mc2"},
 {label:"mc1b",name:"由比ヶ浜さん",jp:"……あなたの番だね、お粥。",id:"…giliranmu ya, buburnya.",expr:"roomwear-cheerful",goto:"mc2"},
 {label:"mc1c",name:"由比ヶ浜さん",jp:"もう、そんなこと言われたら……。じゃあ、正直に言う。しんどい。",id:"Aduh, kalau dibilang begitu…. Kalau begitu kubilang jujur. Aku lemas.",expr:"roomwear-malu",goto:"mc2",voice:"mou-only"},
 {label:"mc2",bg:"dapur",amb:"dapur",jp:"台所でお粥を作った。彼女のレシピメモには、塩は少しだけ、と書いてあった。",id:"Di dapur kubuat bubur. Di catatan resepnya tertulis garamnya sedikit saja.",hideSprite:true},
 {jp:"メモの文字が、少しだけ震えて見えた。",id:"Tulisan di memo terlihat sedikit gemetar.",hideSprite:true},
 {jp:"今度は、私が作る番だった。",id:"Kali ini giliranku yang membuat.",hideSprite:true},
 {bg:"ruangSantai",amb:"rumahJam",jp:"お粥を運ぶと、彼女はゆっくり起き上がって、一口食べた。",id:"Saat kubawakan bubur, dia bangun pelan-pelan dan makan sesuap.",cg:"mamaSakit",hideSprite:true},
 {name:"由比ヶ浜さん",jp:"……おいしい。誰かに作ってもらうの、久しぶり。",id:"…enak. Sudah lama nggak dibuatkan orang.",expr:"roomwear-malu",fx:"warm"},
 {jp:"そのときインターホンが鳴った。隣の部屋の人が咳の音を聞いて心配し、薬とゼリーをドアの前に置いていってくれた。",id:"Saat itu interkom berbunyi. Tetangga sebelah yang mendengar suara batuknya merasa khawatir dan meninggalkan obat serta jeli di depan pintu.",hideSprite:true,sfx:"synth:intercom"},
 {name:"由比ヶ浜さん",jp:"近所の人にも、頼っていいんだね。……私、ずっと一人で頑張ってた。",id:"Ternyata boleh mengandalkan tetangga juga ya. …aku selama ini berusaha sendiri terus.",expr:"roomwear-lembut",voice:"vo-tetangga"},
 {choice:[
   {jp:"「頼るのは、弱さじゃないですよ」",id:"“Mengandalkan orang bukan kelemahan loh.”",fx:{trust:1,open:1},goto:"mc3a"},
   {jp:"「私にも、もっと頼ってください」",id:"“Andalkan aku juga lebih banyak ya.”",fx:{love:1,trust:1},goto:"mc3b"},
   {jp:"「お礼は、元気になってから一緒に」",id:"“Ucapan terima kasihnya nanti bareng setelah sembuh.”",fx:{open:1},goto:"mc3c"}]},
 {label:"mc3a",name:"由比ヶ浜さん",jp:"ふふ。……じゃあ、今日は甘えるね。",id:"Hehe. …kalau begitu hari ini aku manja ya.",expr:"roomwear-malu",voice:"fufu",goto:"mc4"},
 {label:"mc3b",name:"由比ヶ浜さん",jp:"……じゃあ、水、ちょうだい。",id:"…kalau begitu minta air dong.",expr:"roomwear-cheerful",goto:"mc4"},
 {label:"mc3c",name:"由比ヶ浜さん",jp:"うん。一緒に、ありがとうって言おう。",id:"Iya. Bareng-bareng bilang makasih yuk.",expr:"roomwear-lembut",goto:"mc4",voice:"un-un"},
 {label:"mc4",jp:"薬を飲んで、彼女は毛布にくるまって眠ってしまった。部屋の時計だけが進んでいた。",id:"Setelah minum obat, dia tertidur berselimut. Hanya jam di kamar yang terus berdetak.",hideSprite:true},
 {jp:"寝顔が、少しだけ楽そうだった。",id:"Wajah tidurnya terlihat sedikit lebih lega.",hideSprite:true},
 {jp:"私は食器を洗い、置き手紙を残して、そっとドアを閉めた。",id:"Aku mencuci peralatan makan, meninggalkan catatan, lalu menutup pintu pelan-pelan.",hideSprite:true},
 {eyecatch:"翌日",eyecatchId:"Keesokan Harinya",bg:"ruangMakan",amb:"rumahJam",bgm:"apartemen",jp:"翌日の夕方、彼女はエプロン姿で立っていた。顔色はまだ少し悪かった。",id:"Sore hari berikutnya, dia berdiri memakai celemek. Wajahnya masih sedikit pucat.",cg:"mamaPulih",hideSprite:true},
 {name:"由比ヶ浜さん",jp:"おかえり。……昨日はありがとう。今日は、座ってて。",id:"Selamat pulang. …makasih kemarin. Hari ini duduk saja.",cg:"mamaPulih",hideSprite:true,voice:"okaeri"},
 {jp:"食卓には二人分の夕ごはんと、近所の人へのお礼の包みがあった。",id:"Di meja makan ada makan malam untuk dua orang dan bungkusan terima kasih untuk tetangga.",expr:"celemek-lembut"},
 {name:"由比ヶ浜さん",jp:"ふふ、今日は私が作る番。座っててね。",id:"Hehe, hari ini giliranku masak. Duduk saja ya.",expr:"celemek-cheerful",voice:"fufu"},
 {jp:"顔色はまだ少し悪いのに、笑顔は戻っていた。",id:"Wajahnya masih sedikit pucat, tapi senyumnya kembali."},
 {jp:"「無理しないでください。片付けは私が」",id:"“Jangan memaksakan diri. Beres-beres biar aku.”"},
 {name:"由比ヶ浜さん",jp:"えへへ、順番だね。……ありがとう。",id:"Ehehe, gantian ya. …makasih.",expr:"celemek-malu",voice:"ehehe"},
 {name:"由比ヶ浜さん",jp:"ねえ、これからも順番ね。疲れたら、帰ってきて。私が疲れたら、頼るから。",id:"Hei, mulai sekarang gantian ya. Kalau capek, pulang ke sini. Kalau aku capek, aku mengandalkanmu.",expr:"celemek-malu",fx:"warm",voice:"nee-nee"},
 {jp:"「はい。家族みたいに、ですね」",id:"“Iya. Seperti keluarga ya.”"},
 {name:"由比ヶ浜さん",jp:"ふふ、家族みたいに。……じゃあ、隣、空いてるよ。",id:"Hehe, seperti keluarga. …kalau begitu sebelah kosong loh.",expr:"celemek-cheerful",fx:"warm",voice:"fufu"},
 {jp:"食後、近所の人へのお礼を二人で届けた。",id:"Setelah makan, kami berdua mengantarkan bungkusan terima kasih untuk tetangga.",hideSprite:true},
 {jp:"帰る場所は、守るだけじゃなかった。守り合う場所だった。",id:"Tempat pulang itu bukan cuma dijaga, tapi tempat untuk saling menjaga.",hideSprite:true},
 {eyecatch:"一年後",eyecatchId:"Satu Tahun Kemudian — Epilog",bg:"ruangMakan",amb:"rumahJam",bgm:"epilog",jp:"一年後、食卓には私の席が決まっていた。冷蔵庫には、二人の写真。",id:"Satu tahun kemudian, di meja makan kursiku sudah tetap. Di kulkas ada foto kami berdua.",cg:"epilogMama",hideSprite:true},
 {name:"由比ヶ浜さん",jp:"おかえり。今日も疲れた？　お茶、温かいよ。",id:"Selamat pulang. Hari ini capek juga? Tehnya hangat loh.",expr:"lembut",voice:"okaeri"},
 {jp:"「ただいま。……ここが、一番落ち着きます」",id:"“Aku pulang. …di sinilah aku paling merasa tenang.”"},
 {name:"由比ヶ浜さん",jp:"ふふ、じゃあ座って。隣、空いてるよ。",id:"Hehe, kalau begitu duduk. Sebelah kosong loh.",cg:"epilogMama",hideSprite:true,voice:"tonari",fx:"warm"},
 {jp:"帰る場所がある。それだけで、明日が少し軽くなった。",id:"Ada tempat pulang. Hanya itu saja, besok terasa sedikit lebih ringan.",hideSprite:true},
 {name:"由比ヶ浜さん",jp:"ふふ、今日の夕ごはん、好きなものだよ。",id:"Hehe, makan malam hari ini kesukaanmu loh.",expr:"cheerful",voice:"fufu"},
 {jp:"冷蔵庫の写真が、積み重ねた時間を教えてくれた。",id:"Foto di kulkas memberitahu waktu yang sudah kami lewati bersama."},
 {jp:"「ただいま、って言える場所があるのは幸せです」",id:"“Punya tempat untuk bilang aku pulang itu bahagia.”"},
 {name:"由比ヶ浜さん",jp:"えへへ。……じゃあ、これからも帰ってきてね。",id:"Ehehe. …kalau begitu, mulai sekarang pulang ke sini terus ya.",expr:"malu",voice:"ehehe"},
 {end:true},
 {label:"routeBad",bg:"kafeHujan",amb:"hujan",bgm:"badend",eyecatch:"空いた席",eyecatchId:"Bad End — Kursi yang Kosong",jp:"彼女は礼儀正しく微笑んで、バッグを隣の席に置いた。",id:"Dia tersenyum sopan dan meletakkan tasnya di kursi sebelah.",cg:"badTas",hideSprite:true,fx:"cold"},
 {name:"由比ヶ浜さん",jp:"ごめんね、今日は先に帰るね。",id:"Maaf ya, hari ini aku pulang duluan.",expr:"sedih",voice:"gomenne"},
 {jp:"隣の席だけが、雨の音を聞いていた。",id:"Hanya kursi di sebelahku yang mendengarkan suara hujan.",hideSprite:true},
 {jp:"バッグの置かれた席が、壁みたいだった。",id:"Kursi dengan tas di atasnya itu terasa seperti dinding.",cg:"badTas",hideSprite:true},
 {jp:"何を間違えたのか、まだ分からなかった。",id:"Apa yang salah, aku masih nggak paham.",hideSprite:true},
 {jp:"分からないことが、一番怖かった。",id:"Justru nggak paham itu yang paling menakutkan.",hideSprite:true},
 {bg:"kamar",amb:"rumahJam",bgm:"badend",jp:"その夜、部屋でメッセージを送った。返事は短かった。",id:"Malam itu di kamar aku mengirim pesan. Balasannya singkat.",hideSprite:true},
 {jp:"画面の文字が、やけに冷たく見えた。",id:"Tulisan di layar terlihat sangat dingin.",hideSprite:true},
 {jp:"いつもの絵文字も、なかった。",id:"Emoji biasanya pun nggak ada.",hideSprite:true},
 {jp:"「うん、大丈夫だよ。おやすみ」",id:"“Iya, nggak apa-apa. Selamat malam.”",hideSprite:true},
 {eyecatch:"翌日",eyecatchId:"Keesokan Harinya",bg:"kafeHujan",amb:"hujan",bgm:"badend",jp:"翌日の夕方、彼女はいた。でも、紙袋はなかった。",id:"Sore hari berikutnya, dia ada. Tapi nggak ada kantong kertas.",expr:"lembut"},
 {name:"由比ヶ浜さん",jp:"あら、比企谷くん。こんにちは。",id:"Ara, Hikigaya-kun. Halo.",expr:"lembut",voice:"ara-hikigaya"},
 {jp:"挨拶は丁寧だった。丁寧すぎて、距離があった。",id:"Salamnya sopan. Terlalu sopan, sampai terasa ada jarak.",expr:"sedih"},
 {jp:"隣の席に、紙袋はなかった。",id:"Di kursi sebelah, nggak ada kantong kertas."},
 {jp:"空いた席が、答えみたいだった。",id:"Kursi kosong itu seperti jawaban."},
 {choice:[
   {jp:"「あの、最近何かありましたか」",id:"“Anu, belakangan ini ada apa?”",fx:{open:1},goto:"b1a"},
   {jp:"「今日は、プリンないんですか」",id:"“Hari ini nggak ada puding?”",fx:{force:1,trust:-1},goto:"b1b"},
   {jp:"「……そうですね。こんにちは」",id:"“…iya ya. Halo.”",fx:{love:-1},goto:"b1c"}]},
 {label:"b1a",name:"由比ヶ浜さん",jp:"ううん、何もないよ。……ちょっと、疲れてるだけ。",id:"Nggak, nggak ada apa-apa. …cuma sedikit capek saja.",expr:"sedih",goto:"b2"},
 {label:"b1b",name:"由比ヶ浜さん",jp:"……ごめんね、今日は作ってないの。",id:"…maaf ya, hari ini nggak bikin.",expr:"sedih",fx:"cold",goto:"b2",voice:"gomenne"},
 {label:"b1c",name:"由比ヶ浜さん",jp:"うん。……じゃあ、私はそろそろ。",id:"Iya. …kalau begitu aku pamit dulu ya.",expr:"lembut",goto:"b2",voice:"un"},
 {label:"b2",jp:"彼女はカップを空ける前に立ち上がり、椅子を戻した。",id:"Dia berdiri sebelum cangkirnya kosong dan mengembalikan kursinya.",expr:"sedih"},
 {jp:"引き止める言葉が、喉で止まった。",id:"Kata-kata untuk menahannya tersangkut di tenggorokan.",hideSprite:true},
 {jp:"ドアへ向かう足音が、遠くに聞こえた。",id:"Suara langkahnya menuju pintu terdengar makin jauh.",hideSprite:true},
 {name:"由比ヶ浜さん",jp:"じゃあね、比企谷くん。気をつけて。",id:"Sampai jumpa, Hikigaya-kun. Hati-hati ya.",expr:"melambai",voice:"mata-ne"},
 {jp:"ドアのベルが鳴った。隣の席は、もう温かくなかった。",id:"Bel pintu berbunyi. Kursi sebelah sudah nggak hangat lagi.",hideSprite:true},
 {eyecatch:"一週間後",eyecatchId:"Satu Minggu Kemudian",bg:"kafeHujan",amb:"hujan",bgm:"badend",jp:"一週間後、雨の夕方。彼女の席は空いていた。",id:"Satu minggu kemudian, sore hujan. Kursinya kosong.",hideSprite:true},
 {jp:"カウンターの向こうで、バリスタがカップを拭きながら言った。",id:"Di balik konter, barista berkata sambil mengelap cangkir.",hideSprite:true},
 {quote:true,jp:"「最近は、お一人ですね。あのお客さん、もう来ないんですか」",id:"“Belakangan ini sendiri ya. Pelanggan itu sudah nggak datang lagi?”",hideSprite:true,voice:"barista"},
 {jp:"私は窓際の席に座り、ほうじ茶を注文した。一つだけ。",id:"Aku duduk di kursi dekat jendela dan memesan hojicha. Satu saja.",hideSprite:true},
 {jp:"隣の席は、今日も空いていた。",id:"Kursi sebelah hari ini juga kosong.",hideSprite:true},
 {jp:"一つだけ、という注文が寂しかった。",id:"Pesanan cuma satu itu terasa sepi.",hideSprite:true},
 {jp:"バリスタは何も言わず、カップを置いた。",id:"Barista nggak bilang apa-apa dan meletakkan cangkir.",hideSprite:true},
 {choice:[
   {jp:"彼女に連絡を送る",id:"Mengirim pesan padanya",fx:{open:1},goto:"b3a"},
   {jp:"店の前で待ってみる",id:"Mencoba menunggu di depan kafe",fx:{force:1},goto:"b3b"},
   {jp:"何もせず、帰る",id:"Nggak ngapa-ngapain, pulang",fx:{love:-1},goto:"b3c"}]},
 {label:"b3a",jp:"既読はついた。返事は、来なかった。",id:"Pesannya terbaca. Balasannya nggak datang.",hideSprite:true,fx:"cold",goto:"b35"},
 {label:"b3b",jp:"雨の中で三十分待った。彼女は来なかった。",id:"Kutunggu tiga puluh menit di tengah hujan. Dia nggak datang.",hideSprite:true,fx:"cold",goto:"b35"},
 {label:"b3c",jp:"帰り道、傘を忘れたことに気づいた。取りに戻る理由もなかった。",id:"Di jalan pulang, kusadari payungku tertinggal. Nggak ada alasan buat kembali mengambilnya.",hideSprite:true,fx:"cold",goto:"b35"},
 {label:"b35",eyecatch:"数日後",eyecatchId:"Beberapa Hari Kemudian",bg:"kafeCerah",amb:"kafeRamai",bgm:"badend",jp:"数日後、もう一度だけカフェへ行った。彼女は窓際で本を読んでいた。",id:"Beberapa hari kemudian, aku pergi ke kafe sekali lagi. Dia membaca buku di dekat jendela.",expr:"lembut"},
 {jp:"隣の席には、バッグが置かれていた。座る場所は、なかった。",id:"Di kursi sebelah ada tasnya. Nggak ada tempat untuk duduk.",expr:"sedih"},
 {name:"由比ヶ浜さん",jp:"あら、比企谷くん。……今日は、ゆっくりしていってね。",id:"Ara, Hikigaya-kun. …hari ini santai saja ya.",expr:"lembut",voice:"ara-hikigaya"},
 {jp:"彼女は本に視線を戻した。会話は、そこで終わった。",id:"Dia mengembalikan pandangan ke buku. Obrolan berakhir di situ.",expr:"sedih",fx:"cold"},
 {jp:"ページをめくる音だけが、聞こえた。",id:"Hanya suara membalik halaman yang terdengar.",hideSprite:true},
 {jp:"隣のバッグが、座るなと言っていた。",id:"Tas di kursi sebelah seperti bilang, jangan duduk.",hideSprite:true},
 {jp:"私は離れた席に座り、ほうじ茶を頼んだ。冷めるまで、彼女のほうを見られなかった。",id:"Aku duduk di kursi yang jauh dan memesan hojicha. Sampai tehnya dingin, aku nggak bisa melihat ke arahnya.",hideSprite:true},
 {jp:"いつものほうじ茶なのに、苦く感じた。",id:"Padahal hojicha yang biasa, rasanya pahit.",hideSprite:true},
 {jp:"帰り際、彼女は小さく会釈した。昔の笑顔とは、違っていた。",id:"Saat pulang, dia mengangguk kecil. Berbeda dari senyumnya dulu.",expr:"sedih"},
 {bg:"kamar",amb:"hujan",bgm:"badend",jp:"その夜、ベッドの端に座って、謝罪のメッセージを書いては消した。",id:"Malam itu duduk di tepi kasur, aku menulis pesan minta maaf lalu menghapusnya.",cg:"pesanTerhapus",hideSprite:true,fx:"cold"},
 {jp:"『ごめんなさい』も『会いたいです』も、送信ボタンが押せなかった。",id:"“Maaf” pun, “aku ingin bertemu” pun, tombol kirimnya nggak sanggup kutekan.",cg:"pesanTerhapus",hideSprite:true},
 {jp:"画面が暗くなっても、部屋の時計だけが進んでいた。",id:"Meski layar gelap, hanya jam di kamar yang terus berdetak.",hideSprite:true},
 {jp:"謝る機会は、一度だけかもしれない。どう伝えるかで、全部が決まる気がした。",id:"Kesempatan minta maaf mungkin cuma sekali. Rasanya semuanya ditentukan cara menyampaikannya.",hideSprite:true},
 {choice:[
   {jp:"明日、カフェで直接謝る。言い訳はしない",id:"Besok minta maaf langsung di kafe. Tanpa alasan",fx:{open:2,trust:1},goto:"br1"},
   {jp:"長い言い訳の連絡を送る",id:"Mengirim pesan alasan yang panjang",fx:{force:1},goto:"bf1"},
   {jp:"何もせず、彼女が来るのを待つ",id:"Nggak ngapa-ngapain, menunggu dia datang",fx:{love:-1},goto:"bf2"}]},
 {label:"bf1",bg:"kamar",amb:"hujan",bgm:"badend",jp:"長いメッセージを送った。既読はついた。返事は、一行だけだった。",id:"Kukirim pesan panjang. Terbaca. Balasannya cuma satu baris.",hideSprite:true,fx:"cold"},
 {quote:true,jp:"「わかったよ。じゃあね」",id:"“Aku mengerti. Sampai jumpa.”",hideSprite:true,fx:"cold"},
 {jp:"言い訳の長さだけが、距離になった。",id:"Panjangnya alasanku justru jadi jarak di antara kami.",hideSprite:true,goto:"b4"},
 {label:"bf2",eyecatch:"翌日",eyecatchId:"Keesokan Harinya",bg:"kafeHujan",amb:"hujan",bgm:"badend",jp:"翌日、カフェで待った。彼女は来なかった。隣の席は、最初から空いていた。",id:"Hari berikutnya, kutunggu di kafe. Dia nggak datang. Kursi sebelah sejak awal kosong.",hideSprite:true,fx:"cold"},
 {jp:"待てば来る、という考えが一番甘かった。",id:"Berpikir dia pasti datang kalau kutunggu itu naif sekali.",hideSprite:true},
 {jp:"謝る勇気もなく、ただ席を見ていた。",id:"Tanpa keberanian minta maaf, aku hanya menatap kursi itu.",hideSprite:true,goto:"b4"},
 {label:"br1",eyecatch:"翌日",eyecatchId:"Keesokan Harinya — Minta Maaf",bg:"kafeHujan",amb:"hujan",bgm:"badend",jp:"翌日の夕方、彼女は窓際の席にいた。隣の席には、やっぱりバッグがあった。",id:"Sore hari berikutnya, dia ada di kursi dekat jendela. Di kursi sebelah tetap ada tasnya.",expr:"lembut"},
 {jp:"私は離れた場所に立ち、頭を下げた。",id:"Aku berdiri agak jauh dan menundukkan kepala.",cg:"badMintaMaaf",hideSprite:true},
 {jp:"心臓が、うるさいくらい鳴っていた。",id:"Jantungku berdetak sangat berisik.",hideSprite:true},
 {jp:"言い訳はしない。そう決めて、顔を上げた。",id:"Aku nggak akan beralasan. Dengan tekad itu, kuangkat wajahku.",hideSprite:true},
 {jp:"「本当にすみませんでした。あなたの好意を当たり前にして、傷つけてしまいました。言い訳はしません」",id:"“Aku benar-benar minta maaf. Kebaikanmu kuanggap biasa saja sampai menyakitimu. Aku nggak akan beralasan.”",cg:"badMintaMaaf",hideSprite:true},
 {name:"由比ヶ浜さん",jp:"……うん。聞こえたよ。……でも、すぐには戻れない。",id:"…iya. Kedengaran kok. …tapi aku nggak bisa langsung kembali seperti dulu.",expr:"sedih",fx:"cold",voice:"un"},
 {jp:"その言葉が、思ったより優しかった。",id:"Kata-kata itu lebih lembut dari yang kukira."},
 {jp:"優しいからこそ、待たなければいけなかった。",id:"Justru karena lembut, aku harus menunggu."},
 {choice:[
   {jp:"「わかりました。急ぎません」",id:"“Aku mengerti. Aku nggak buru-buru.”",fx:{trust:1,open:1},goto:"br2a"},
   {jp:"「じゃあ、今日は帰ります。また、いつか」",id:"“Kalau begitu hari ini aku pulang. Sampai suatu hari nanti.”",fx:{trust:1},goto:"br2b"},
   {jp:"「お願いです、もう一度だけ」",id:"“Kumohon, sekali lagi saja.”",fx:{force:1,trust:-1},goto:"br2c"}]},
 {label:"br2a",name:"由比ヶ浜さん",jp:"……ありがとう。そう言ってくれて。",id:"…makasih. Sudah bilang begitu.",expr:"lembut",goto:"br3",voice:"arigatou"},
 {label:"br2b",name:"由比ヶ浜さん",jp:"うん。……気をつけて帰ってね。",id:"Iya. …hati-hati pulangnya ya.",expr:"lembut",goto:"br3",voice:"mata-ne"},
 {label:"br2c",name:"由比ヶ浜さん",jp:"……それは、ダメ。お願いされると、苦しくなる。",id:"…itu nggak boleh. Kalau dimohon begitu, rasanya menyakitkan.",expr:"sedih",fx:"cold",goto:"br2d",voice:"vo-tolak"},
 {label:"br3",jp:"私は店を出た。ドアのベルが鳴って、雨の匂いがした。",id:"Aku keluar dari kafe. Bel pintu berbunyi dan tercium bau hujan.",hideSprite:true},
 {eyecatch:"一週間後",eyecatchId:"Satu Minggu Kemudian",bg:"kafeHujan",amb:"hujan",bgm:"cerah",jp:"一週間後の夕方、窓際の席で彼女が本を読んでいた。隣の席には、何もなかった。",id:"Sore satu minggu kemudian, dia membaca buku di kursi dekat jendela. Di kursi sebelah nggak ada apa-apa.",expr:"lembut"},
 {name:"由比ヶ浜さん",jp:"あら、比企谷くん。……隣、空いてるよ。今日は、ゆっくりしていって。",id:"Ara, Hikigaya-kun. …sebelah kosong loh. Hari ini santai saja.",expr:"lembut",voice:"ara-hikigaya"},
 {jp:"私は隣に座った。距離はまだ少しあった。でも、席は戻ってきていた。",id:"Aku duduk di sebelahnya. Jaraknya masih sedikit terasa. Tapi kursinya sudah kembali.",expr:"malu"},
 {jp:"ほうじ茶の湯気が、二人のあいだを温めた。",id:"Uap hojicha menghangatkan antara kami berdua."},
 {jp:"「隣、座らせてくれてありがとうございます」",id:"“Makasih sudah membiarkanku duduk di sebelah.”"},
 {name:"由比ヶ浜さん",jp:"ふふ。……少しずつ、ね。焦らなくていいよ。",id:"Hehe. …pelan-pelan ya. Nggak usah buru-buru.",expr:"lembut",voice:"fufu"},
 {name:"由比ヶ浜さん",jp:"ふふ。……ほうじ茶、甘くないやつだよね。",id:"Hehe. …hojicha yang nggak manis kan.",expr:"lembut",fx:"warm",voice:"ufufu"},
 {jp:"「覚えててくれたんですね」",id:"“Kamu masih ingat ya.”"},
 {name:"由比ヶ浜さん",jp:"うん。……急がなくていいから。私も、ここで待ってる。",id:"Iya. …nggak usah buru-buru. Aku juga menunggu di sini.",expr:"malu",fx:"warm",voice:"un"},
 {jp:"帰り際、彼女は小さく手を振った。昔より小さく、でも確かに。",id:"Saat pulang, dia melambai kecil. Lebih kecil dari dulu, tapi pasti.",expr:"melambai"},
 {jp:"その小さな手が、希望みたいだった。",id:"Tangan kecil itu seperti harapan.",hideSprite:true},
 {jp:"今度は、当たり前にしない。そう決めた。",id:"Kali ini aku nggak akan menganggapnya biasa. Begitu tekadku.",hideSprite:true},
 {jp:"失いかけた席は、謝る勇気を出したことで、ゆっくり戻ってきた。",id:"Tempat yang hampir hilang itu perlahan kembali, karena aku berani minta maaf.",hideSprite:true,routeSet:"routeReconcile"},
 {end:true},
 {label:"br2d",jp:"私は店を出た。お願いして戻れる距離ではなかった。",id:"Aku keluar dari kafe. Jarak di antara kami bukan sesuatu yang bisa hilang hanya dengan memohon.",hideSprite:true,goto:"b4"},
 {label:"b4",eyecatch:"一か月後",eyecatchId:"Satu Bulan Kemudian",bg:"kafeHujan",amb:"hujan",bgm:"badend",jp:"一か月後、カフェはいつもどおり明るかった。",id:"Satu bulan kemudian, kafe terang seperti biasanya.",hideSprite:true},
 {jp:"メニューは季節のものに変わっていた。でも、隣の席だけは空いたままだった。",id:"Menu sudah berganti mengikuti musim. Tapi kursi sebelah saja yang tetap kosong.",cg:"kursiKosong",hideSprite:true},
 {jp:"季節は進んだのに、席だけがあの日のままだった。",id:"Musim sudah berganti, tapi kursi itu saja yang tetap seperti hari itu.",hideSprite:true},
 {jp:"座る理由も、待つ理由も、もうなかった。",id:"Alasan duduk dan alasan menunggu sudah nggak ada.",hideSprite:true},
 {jp:"私はほうじ茶を頼んだ。甘くないやつを、彼女は覚えていた。",id:"Kupesan hojicha. Dulu, dia mengingat pesananku yang nggak manis itu.",hideSprite:true},
 {jp:"窓の外では雨が降っていた。誰かが傘を畳む音がした。",id:"Di luar jendela hujan turun. Terdengar suara seseorang melipat payung.",hideSprite:true},
 {jp:"振り返った。知らない人だった。",id:"Aku menoleh. Orang yang nggak kukenal.",hideSprite:true,fx:"cold"},
 {jp:"失ったのは、彼女だけじゃなかった。素直になれたはずの自分も、置いてきた。",id:"Yang hilang bukan cuma dia. Aku juga kehilangan diriku yang seharusnya berani jujur.",hideSprite:true},
 {jp:"カップが空になった。隣の席は、空いたままだった。",id:"Cangkirku kosong. Kursi sebelah tetap kosong.",hideSprite:true},
 {jp:"立ち上がるのに、少し時間がかかった。",id:"Untuk berdiri, butuh sedikit waktu.",hideSprite:true},
 {jp:"私は店を出た。雨は、まだ止む気配がなかった。",id:"Aku keluar dari kafe. Hujan belum menunjukkan tanda akan reda.",hideSprite:true},
 {end:true}
];
const byLabel={}; N.forEach((n,i)=>{if(n.label)byLabel[n.label]=i});

let state={i:0,love:2,trust:2,open:0,force:0,showId:!!SETTINGS.showId,started:false,
  playerJp:localStorage.getItem("vn-gahamama-playerJp")||"比企谷",
  playerRomaji:localStorage.getItem("vn-gahamama-playerRomaji")||"Hikigaya"};
function pname(t){return (t||"").split("比企谷").join(state.playerJp).split("Hikigaya").join(state.playerRomaji)}
let backlog=[], typing=null, curExpr=null, frontIsA=true, autoOn=false, autoTimer=null;
let skipOn=false, skipTimer=null, curWasRead=false;
const readSet=new Set(Array.isArray(safeParse("vn-gahamama-read",[]))?safeParse("vn-gahamama-read",[]):[]);
const readKeys=new Set(Array.isArray(safeParse("vn-gahamama-read2",[]))?safeParse("vn-gahamama-read2",[]):[]);
function nodeKey(i){let lab=null,off=i;for(let j=i;j>=0;j--){if(N[j]&&N[j].label){lab=N[j].label;off=i-j;break}}
  return lab?lab+"+"+off:"idx"+i}
function isRead(i){return readKeys.has(nodeKey(i)+"|"+((N[i]&&N[i].jp)||""))||readKeys.has(nodeKey(i))||readSet.has(i)}
function markRead(i){const k=nodeKey(i)+"|"+((N[i]&&N[i].jp)||"");
  if(!readKeys.has(k)){readKeys.add(k);
    try{localStorage.setItem("vn-gahamama-read2",JSON.stringify([...readKeys]))}catch(e){}}
  if(!readSet.has(i)){readSet.add(i);
    try{localStorage.setItem("vn-gahamama-read",JSON.stringify([...readSet]))}catch(e){}}}
function stopSkip(msg){skipOn=false;clearTimeout(skipTimer);
  const b=$("btnSkip");if(b)b.classList.remove("on");if(msg)toast(msg)}
function scheduleAuto(){clearTimeout(autoTimer);
  if(autoOn&&state.started)autoTimer=setTimeout(()=>{if(!typing)advance()},900+SETTINGS.autoDelay*36)}

let loadedScene=null;
function saveMeta(){let lab=null,off=state.i,chap="",chapId="";
  for(let j=state.i;j>=0;j--){if(!chap&&N[j]&&N[j].eyecatch){chap=N[j].eyecatch;chapId=N[j].eyecatchId||""}
    if(!lab&&N[j]&&N[j].label){lab=N[j].label;off=state.i-j}
    if(chap&&lab)break}
  return {v:2,label:lab,offset:off,jp:(N[state.i]||{}).jp||"",route:state.route||(lab&&lab.startsWith("route")?lab:""),
    chapter:chap,chapterId:chapId,
    scene:{bg:curBg,amb:curAmb,bgm:sceneBgm||curBgm,expr:curExpr,
      hide:!!(N[state.i]&&N[state.i].hideSprite)||$("spriteWrap").classList.contains("hidden")}}}
function save(slot){try{localStorage.setItem("vn-gahamama-"+slot,JSON.stringify({state,backlog,meta:saveMeta()}))}catch(e){if(slot!=="auto")toast("保存できない · Penyimpanan penuh, gagal menyimpan");return false}
  toast(slot==="auto"?"":"保存しました · Tersimpan 💾");return true}
function validState(st){return st&&Number.isInteger(st.i)&&st.i>=0&&st.i<N.length&&
  ["love","trust","open","force"].every(k=>Number.isFinite(st[k]))}
function load(slot){try{const d=JSON.parse(localStorage.getItem("vn-gahamama-"+slot));
  if(!d||!validState(d.state))return false;
  state=Object.assign({showId:true,started:false,playerJp:"比企谷",playerRomaji:"Hikigaya"},d.state);
  /* migrasi label: posisi dipulihkan dari label+offset, tahan sisipan node baru */
  loadedScene=null;
  if(d.meta&&d.meta.label&&byLabel[d.meta.label]!=null){
    state.i=Math.min(N.length-1,byLabel[d.meta.label]+(d.meta.offset||0));
    if(d.meta.jp&&N[state.i]&&N[state.i].jp!==d.meta.jp){
      for(let j=Math.max(0,state.i-6);j<Math.min(N.length,state.i+7);j++)
        if(N[j]&&N[j].jp===d.meta.jp){state.i=j;break}}
    loadedScene=d.meta.scene||null}
  backlog=Array.isArray(d.backlog)?d.backlog:[];return true}catch(e){return false}}
function toast(msg,ms){if(!msg)return;const t=$("toast");
  if(msg.includes(" · ")){const parts=msg.split(" · ");
    msg=SETTINGS.lang==="jp"?parts[0]:parts.slice(1).join(" · ")}
  t.textContent=msg;t.classList.add("show");
  clearTimeout(t._h);t._h=setTimeout(()=>t.classList.remove("show"),ms||1600)}

function meters(pulse,delta){
  const setFill=(id,v)=>{const p=Math.max(6,Math.min(100,12+v*8.8))/100;
    const r=$(id);r.setAttribute("y",40*(1-p));r.setAttribute("height",40*p)};
  setFill("fillLove",state.love);setFill("fillTrust",state.trust);
  if(pulse){const m=$(pulse);m.classList.remove("pulse");void m.offsetWidth;m.classList.add("pulse");
    if(delta){const f=document.createElement("div");f.className="floatup";
      f.textContent=(delta>0?"+":"")+delta;
      f.style.color=pulse==="meterLove"?"#ff8fab":"#5fe3c8";
      m.appendChild(f);setTimeout(()=>f.remove(),1150)}}
}
function setExpr(expr){
  if(!expr)return;
  if(expr===curExpr){$("spriteWrap").classList.remove("hidden");return}
  curExpr=expr;
  const front=frontIsA?$("spriteA"):$("spriteB"), back=frontIsA?$("spriteB"):$("spriteA");
  $("spriteWrap").classList.toggle("edge-right",expr==="melambai"||expr==="celemek-melambai");
  $("spriteSway").style.transform=expr.startsWith("pantai-")?"scale(1.22)":"";
  back.src=ASSETS.sprites[expr]||""; back.style.opacity=1; front.style.opacity=0; frontIsA=!frontIsA;
  $("spriteWrap").classList.remove("hidden");
  $("spriteSway").className = (expr==="teasing"||expr==="teasing-grin"||expr==="celemek-teasing"||expr.endsWith("-teasing"))?"tiltL":((expr==="ara-ara"||expr==="celemek-ara-ara")?"tiltR":"");
  $("spriteBlink").style.opacity=0;
}
function scheduleBlink(){setTimeout(()=>{const b=$("spriteBlink");
  if(document.body.classList.contains("playing")&&curExpr==="lembut"&&!typing&&ASSETS.sprites["lembut-kedip"]){
    b.src=ASSETS.sprites["lembut-kedip"];b.style.opacity=1;
    setTimeout(()=>{b.style.opacity=0},110);}
  scheduleBlink()},2800+Math.random()*2200)}
scheduleBlink();
const FURIGANA={"分かる":"わかる","俺":"おれ","夕方":"ゆうがた","六時":"ろくじ","雨宿り":"あまやどり","雨宿":"あまやど","気配":"けはい","駅前":"えきまえ","店内":"てんない","満席":"まんせき","窓際":"まどぎわ","比企谷":"ひきがや","桃色":"ももいろ","由比ヶ浜":"ゆいがはま","近所":"きんじょ","久しぶり":"ひさしぶり","仕事":"しごと","連絡":"れんらく","相変わらず":"あいかわらず","彼女":"かのじょ","注文":"ちゅうもん","正直":"しょうじき","最近":"さいきん","大丈夫":"だいじょうぶ","心配":"しんぱい","今日":"きょう","頑張":"がんば","会話":"かいわ","意外":"いがい","何年":"なんねん","明日":"あした","天気":"てんき",
"改札":"かいさつ","袖":"そで","電車":"でんしゃ","窓":"まど","自分":"じぶん","顔":"かお","理由":"りゆう","翌日":"よくじつ","約束":"やくそく","店":"みせ","明":"あ","改装工事":"かいそうこうじ","お知らせ":"おしらせ","一週間":"いっしゅうかん","休業":"きゅうぎょう","椅子":"いす","机":"つくえ","前提":"ぜんてい","帰":"かえ","買":"か","袋":"ふくろ","両手":"りょうて","昨日":"きのう","連絡先":"れんらくさき","交換":"こうかん","今週":"こんしゅう","土曜日":"どようび","夕":"ゆう","三日":"みっか","時間":"じかん","十分":"じゅうぶん","答":"こた","住所":"じゅうしょ","家":"いえ","誰":"だれ","久":"ひさ","無理":"むり","話":"はな","明日":"あした","画面":"がめん","増":"ふ","駅":"えき","反対":"はんたい","道":"みち","歩":"ある","五時":"ごじ","前":"まえ","立":"た","小":"ちい","箱":"はこ","勇気":"ゆうき","声":"こえ","三階":"さんがい","上":"あ","廊下":"ろうか","奥":"おく","開":"あ","味噌汁":"みそしる","焼":"や","魚":"さかな","匂":"にお","桃色":"ももいろ","着":"き","姿":"すがた","近":"ちか","洗面所":"せんめんじょ","手":"て","洗":"あら","元":"もと","位置":"いち","戻":"もど","台所":"だいどころ","向":"む","鍋":"なべ","静":"しず","揺":"ゆ","上":"うえ","残":"のこ","座":"すわ","切":"き","包丁":"ほうちょう","貸":"か","寝":"ね","立":"た","見":"み","急":"きゅう","言":"い","気":"き","音":"おと","二人分":"ふたりぶん","食器":"しょっき","並":"なら","思":"おも","簡単":"かんたん","食卓":"しょくたく","ほうれん草":"ほうれんそう","多":"おお","冷":"さ","箸":"はし","取":"と","作":"つく","夕":"ゆう","味":"あじ","濃":"こ","一口":"ひとくち","飲":"の","毎日":"まいにち","文句":"もんく","食後":"しょくご","茶":"ちゃ","冷蔵庫":"れいぞうこ","写真":"しゃしん","一人":"ひとり","静":"しず","暗":"くら","失礼":"しつれい","湯":"ゆ","両手":"りょうて","持":"も","片付":"かたづ","二人":"ふたり","皿":"さら","置":"お","場所":"ばしょ","一度":"いちど","間違":"まちが","時計":"とけい","八時":"はちじ","過":"す","玄関":"げんかん","靴":"くつ","履":"は","半分":"はんぶん","来週":"らいしゅう","報告":"ほうこく","助":"たす","合鍵":"あいかぎ","早":"はや","閉":"と","外":"そと","上":"あ","傘":"かさ","持":"も","困":"こま","戻":"もど","礼儀正":"れいぎただ","微笑":"ほほえ","先":"さき","秘密":"ひみつ","奢":"おご","笑":"わら","疲":"つか","頑張":"がんば","肩":"かた","力":"ちから","抜":"ぬ","帰":"かえ","場所":"ばしょ","身":"み","寄":"よ","二人":"ふたり","距離":"きょり",
"小ねぎ":"こねぎ","簡単":"かんたん","机の上":"つくえのうえ","上が":"あが","話さ":"はなさ","雨":"あめ","止":"と","傘":"かさ","忘":"わす","日":"ひ","限":"かぎ","逃":"に","込":"こ","空":"あ","席":"せき","隣":"となり","座":"すわ","髪":"かみ","後":"うし","色":"いろ","母":"かあ","昔":"むかし","住":"す","人":"ひと","姉":"ねえ","見":"み","覚":"おぼ","嬉":"うれ","肩":"かた","濡":"ぬ","店":"みせ","私":"わたし","温":"あたた","二":"ふた","一":"ひと","前":"まえ","置":"お","聞":"き","忙":"いそが","目":"め","下":"した","暗":"くら","疲":"つか","慣":"な","少":"すこ","音":"おと","続":"つづ","甘":"あま","好":"す","外":"そと","弱":"よわ","帰":"かえ","話":"はなし","誘":"さそ","分":"わ","同僚":"どうりょう","女性":"じょせい","嫉妬":"しっと","一番":"いちばん","休":"やす","夏":"なつ","服":"ふく","土曜日":"どようび","十一時":"じゅういちじ","淡":"あわ","色":"いろ","鏡":"かがみ","白":"しろ","海":"うみ","両方":"りょうほう","大事":"だいじ","紙袋":"かみぶくろ","最初":"さいしょ","一か月後":"いっかげつご","潮":"しお","匂":"にお","麦わら帽子":"むぎわらぼうし","砂浜":"すなはま","坂道":"さかみち","波打":"なみう","際":"ぎわ","素足":"すあし","冷":"つめ","靴":"くつ","脱":"ぬ","水":"みず","夕日":"ゆうひ","翌週":"よくしゅう","夏祭":"なつまつ","神社":"じんじゃ","参道":"さんどう","提灯":"ちょうちん","紺色":"こんいろ","浴衣":"ゆかた","桜":"さくら","柄":"がら","灯":"あか","写真":"しゃしん","屋台":"やたい","焼":"や","花火":"はなび","数日後":"すうじつご","熱":"ねつ","薬局":"やっきょく","解熱剤":"げねつざい","弱":"よわ","壁":"かべ","粥":"かゆ","泊":"と","負担":"ふたん","信":"しん","対等":"たいとう","好":"す","離":"はな","重":"かさ","一年後":"いちねんご","台所":"だいどころ","指輪":"ゆびわ","予約":"よやく","指":"ゆび","青":"あお","限界":"げんかい","禁止":"きんし","倒":"たお","視界":"しかい","揺":"ゆ","駆":"か","寄":"よ","真":"ま","呼":"よ","連":"つ","天井":"てんじょう","回":"まわ","鍋":"なべ","運":"はこ","涙":"なみだ","毛布":"もうふ","眠":"ねむ","翌朝":"よくあさ","目覚":"めざ","朝":"あさ","置":"お","手紙":"てがみ","電球":"でんきゅう","替":"か","頼":"たよ","苦手":"にがて","転勤":"てんきん","支社":"ししゃ","切":"き","出":"だ","震":"ふる","断":"ことわ","祝":"いわ","鍵":"かぎ","光":"ひか","恋人":"こいびと","家族":"かぞく","重":"おも","写真":"しゃしん","決":"き","返事":"へんじ","短":"みじか","挨拶":"あいさつ","丁寧":"ていねい","距離":"きょり","空":"あ","立":"た","戻":"もど","温":"あたた","二週間後":"にしゅうかんご","改装":"かいそう","終":"お","新":"あたら","畳":"たた","知":"し","失":"うしな","素直":"すなお","置":"お","見":"み","恋人":"こいびと","水族館":"すいぞくかん","翌週":"よくしゅう","青い":"あおい","魚":"さかな","光":"ひかり","指先":"ゆびさき","緊張":"きんちょう","勇気":"ゆうき","夕方":"ゆうがた","改札":"かいさつ","台所":"だいどころ","味見":"あじみ","塩":"しお","雨音":"あまおと","終電":"しゅうでん","毛布":"もうふ","朝ごはん":"あさごはん","窓際":"まどぎわ","心臓":"しんぞう","娘":"むすめ","結衣":"ゆい","紹介":"しょうかい","指輪":"ゆびわ","結婚":"けっこん","家族":"かぞく","約束":"やくそく","帰り道":"かえりみち","手":"て","温かい":"あたたかい","頬":"ほお","涙":"なみだ","笑顔":"えがお","一生":"いっしょう","隣":"となり","結婚式":"けっこんしき","花束":"はなたば","妊娠":"にんしん","赤ちゃん":"あかちゃん","お腹":"おなか","病院":"びょういん","帽子":"ぼうし","靴下":"くつした","熱":"ねつ","薬":"くすり","近所":"きんじょ","順番":"じゅんばん","謝":"あやま","許":"ゆる","言い訳":"いいわけ","好意":"こうい","当たり前":"あたりまえ","勇気":"ゆうき","夫婦":"ふうふ","三か月後":"さんかげつご","数か月後":"すうかげつご","売り場":"うりば","包み":"つつみ","置き手紙":"おきてがみ","顔色":"かおいろ","連絡":"れんらく","合鍵":"あいかぎ","言葉":"ことば","一緒":"いっしょ","本当":"ほんとう","今度":"こんど","買い物":"かいもの","楽しみ":"たのしみ","部屋":"へや","考え":"かんが","気持ち":"きもち","時間":"じかん","今日":"きょう","明日":"あした","昨日":"きのう","去年":"きょねん","今年":"ことし","来年":"らいねん","毎朝":"まいあさ","毎晩":"まいばん","今夜":"こんや","今朝":"けさ","今":"いま","何":"なに","何も":"なにも","何か":"なにか","誰":"だれ","何で":"なんで","何故":"なぜ","一番":"いちばん","二番":"にばん","三人":"さんにん","二人":"ふたり","一人":"ひとり","大人":"おとな","子供":"こども","子ども":"こども","学生":"がくせい","先生":"せんせい","友達":"ともだち","友人":"ゆうじん","家族":"かぞく","母親":"ははおや","父親":"ちちおや","娘":"むすめ","息子":"むすこ","妻":"つま","夫":"おっと","結婚":"けっこん","仕事":"しごと","会社":"かいしゃ","電車":"でんしゃ","駅":"えき","店":"みせ","家":"いえ","台所":"だいどころ","玄関":"げんかん","窓":"まど","椅子":"いす","机":"つくえ","本":"ほん","手紙":"てがみ","写真":"しゃしん","映画":"えいが","音楽":"おんがく","歌":"うた","声":"こえ","音":"おと","雨":"あめ","雪":"ゆき","風":"かぜ","海":"うみ","山":"やま","川":"かわ","空":"そら","星":"ほし","月":"つき","太陽":"たいよう","朝":"あさ","昼":"ひる","夜":"よる","夕方":"ゆうがた","午前":"ごぜん","午後":"ごご","週間":"しゅうかん","か月":"かげつ","年間":"ねんかん","天気":"てんき","晴れ":"はれ","曇り":"くもり","暑い":"あつい","寒い":"さむい","冷たい":"つめたい","暖かい":"あたたかい","温かい":"あたたかい","涼しい":"すずしい","美味しい":"おいしい","甘い":"あまい","辛い":"からい","苦い":"にがい","酸っぱい":"すっぱい","嬉しい":"うれしい","楽しい":"たのしい","悲しい":"かなしい","寂しい":"さびしい","怖い":"こわい","恥ずかしい":"はずかしい","忙しい":"いそがしい","難しい":"むずかしい","易しい":"やさしい","優しい":"やさしい","強い":"つよい","弱い":"よわい","大きい":"おおきい","小さい":"ちいさい","新しい":"あたらしい","古い":"ふるい","近い":"ちかい","遠い":"とおい","早い":"はやい","遅い":"おそい","多い":"おおい","少ない":"すくない","高い":"たかい","安い":"やすい","明るい":"あかるい","暗い":"くらい","重い":"おもい","軽い":"かるい","長い":"ながい","短い":"みじかい","広い":"ひろい","狭い":"せまい","太い":"ふとい","細い":"ほそい","厚い":"あつい","薄い":"うすい","深い":"ふかい","浅い":"あさい","行く":"いく","来る":"くる","帰る":"かえる","歩く":"あるく","走る":"はしる","止まる":"とまる","座る":"すわる","立つ":"たつ","寝る":"ねる","起きる":"おきる","食べる":"たべる","飲む":"のむ","見る":"みる","聞く":"きく","話す":"はなす","読む":"よむ","書く":"かく","買う":"かう","売る":"うる","作る":"つくる","会う":"あう","知る":"しる","思う":"おもう","考える":"かんがえる","忘れる":"わすれる","覚える":"おぼえる","教える":"おしえる","習う":"ならう","働く":"はたらく","休む":"やすむ","遊ぶ":"あそぶ","泳ぐ":"およぐ","笑う":"わらう","泣く":"なく","怒る":"おこる","驚く":"おどろく","待つ":"まつ","持つ":"もつ","取る":"とる","置く":"おく","開ける":"あける","閉める":"しめる","入る":"はいる","出る":"でる","上がる":"あがる","下がる":"さがる","渡る":"わたる","曲がる":"まがる","止む":"やむ","降る":"ふる","晴れる":"はれる","曇る":"くもる","吹く":"ふく","光る":"ひかる","鳴る":"なる","揺れる":"ゆれる","触れる":"ふれる","掴む":"つかむ","離れる":"はなれる","近づく":"ちかづく","遠ざかる":"とおざかる","振り返る":"ふりかえる","見上げる":"みあげる","見下ろす":"みおろす","覗き込む":"のぞきこむ","思い出す":"おもいだす","気がつく":"きがつく","気づく":"きづく","約束":"やくそく","秘密":"ひみつ","理由":"りゆう","問題":"もんだい","質問":"しつもん","答え":"こたえ","意味":"いみ","名前":"なまえ","住所":"じゅうしょ","電話":"でんわ","番号":"ばんごう","値段":"ねだん","お金":"おかね","財布":"さいふ","切符":"きっぷ","荷物":"にもつ","傘":"かさ","帽子":"ぼうし","眼鏡":"めがね","時計":"とけい","鍵":"かぎ","鞄":"かばん","靴":"くつ","服":"ふく","指輪":"ゆびわ","花束":"はなたば","花火":"はなび","祭り":"まつり","神社":"じんじゃ","浴衣":"ゆかた","桜":"さくら","紅葉":"もみじ","雪だるま":"ゆきだるま","空いた":"あいた","空いて":"あいて","空き":"あき","空く":"あく","上":"うえ","上がる":"あがる","上げる":"あげる","話し":"はなし","話す":"はなす","冷める":"さめる","冷ます":"さます","重ねる":"かさねる","重い":"おもい","話した":"はなした","見上げる":"みあげる","空けて":"あけて","冷めちゃう":"さめちゃう","閉まる":"しまる","下がる":"さがる","重なる":"かさなる","光って":"ひかって","大切":"たいせつ","出て":"でて","人生":"じんせい","青春":"せいしゅん","社会人":"しゃかいじん","軒先":"のきさき","数回":"すうかい","相手":"あいて","部屋着":"へやぎ","着替えて":"きがえて","来て":"きて","来た":"きた","中":"なか","食べて":"たべて","待つ":"まつ","行って":"いって","合わせ":"あわせ","送る":"おくる","会う":"あう","触れる":"ふれる","振る":"ふる","押す":"おす","鳴る":"なる","寂しい":"さびしい","名前":"なまえ","大きい":"おおきい","生まれる":"うまれる","違う":"ちがう","晴れる":"はれる","感じる":"かんじる","掴む":"つかむ","同じ":"おなじ","返す":"かえす","相談":"そうだん","似る":"にる","遠い":"とおい","優しい":"やさしい","願う":"ねがう","伝える":"つたえる","怖い":"こわい","頭":"あたま","入る":"はいる","春":"はる","悪い":"わるい","口":"くち","用事":"ようじ","間":"あいだ","反対":"はんたい","変わる":"かわる","息":"いき","横":"よこ","文字":"もじ","読む":"よむ","振った":"ふった","振っていた":"ふっていた","振り返って":"ふりかえって","鳴った":"なった","鳴って":"なって","感じた":"かんじた","楽しかった":"たのしかった","頷いた":"うなずいた","待った":"まった","送った":"おくった","触れた":"ふれた","触っていた":"さわっていた","迎えて":"むかえて","頃":"ころ","似合って":"にあって","食べよ":"たべよ","食べた":"たべた","収まった":"おさまった","年末":"ねんまつ","来なかった":"こなかった","押した":"おした","押しながら":"おしながら","響いた":"ひびいた","来ます":"きます","消えていた":"きえていた","書いて":"かいて","反則":"はんそく","綺麗":"きれい","無かった":"なかった","四日後":"よっかご","渡して":"わたして","別れて":"わかれて","背中":"せなか","見送って":"みおくって","行こ":"いこ","冗談":"じょうだん","怖くて":"こわくて","待って":"まって","名残惜しそう":"なごりおしそう","掴んだ":"つかんだ","掴んでいた":"つかんでいた","来ましょう":"きましょう","差し出した":"さしだした","結局":"けっきょく","感触":"かんしょく","認めて":"みとめて","浮かべて":"うかべて","大好き":"だいすき","握った":"にぎった","生活":"せいかつ","食品売り場":"しょくひんうりば","行った":"いった","任せて":"まかせて","寂しく":"さびしく","寂しそう":"さびしそう","数週間後":"すうしゅうかんご","内緒":"ないしょ","消した":"けした","撮ろ":"とろ","進んでいた":"すすんでいた","既読":"きどく","読んでいた":"よんでいた","第一章":"だいいっしょう","第二章":"だいにしょう","拭いながら":"ふいながら","探す":"さがす","視線":"しせん","行き来":"いきき","高校":"こうこう","同級生":"どうきゅうせい","親しく":"したしく","卒業":"そつぎょう","五年":"ごねん","街":"まち","移り":"うつり","引っ越した":"ひっこした","会わなかった":"あわなかった","沈黙":"ちんもく","怖く":"こわく","礼":"れい","得意":"とくい","通り":"とおり","足":"あし","動かなかった":"うごかなかった","探していた":"さがしていた","嘘":"うそ","悪":"あく","会いたくて":"あいたくて","来ました":"きました","割に":"わりに","隠しても":"かくしても","騙されて":"だまされて","大変":"たいへん","同級":"どうきゅう","章":"しょう","番だった":"ばんだった","合って":"あって","入って":"はいって","迎えてくれた":"むかえてくれた","待ってくれた":"まってくれた","惜しそう":"おしそう","披露宴":"ひろうえん","会計":"かいけい","いい子":"いいこ","迷惑":"めいわく","卵":"たまご","牛乳":"ぎゅうにゅう","試食":"ししょく","掃除":"そうじ","大晦日":"おおみそか","振り返った":"ふりかえった","逃げ場":"にげば","袋詰め":"ふくろづめ","丁寧":"ていねい","折られて":"おられて","控えめ":"ひかえめ","用":"よう","欲張り":"よくばり","辞めたい":"やめたい","辞めたら":"やめたら","養って":"やしなって","強く":"つよく","名残惜しかった":"なごりおしかった","本降り":"ほんぶり","柄":"え","支える":"ささえる","軽く":"かるく","払った":"はらった","速度":"そくど","落ちた":"おちた","送られる":"おくられる","側":"がわ","映る":"うつる","緩んで":"ゆるんで","積まれて":"つまれて","持ち直し":"もちなおし","代わり":"かわり","伺います":"うかがいます","待てません":"まてません","食べに":"たべに","その場":"そのば","違って":"ちがって","何度も":"なんども","寝返り":"ねがえり","打った":"うった","最後":"さいご","まな板":"まないた","触れない":"ふれない","距離":"きょり","食べ終わる":"たべおわる","不意打ち":"ふいうち","防御":"ぼうぎょ","粒":"つぶ","崩れた":"くずれた","我慢":"がまん","一人暮らし":"ひとりぐらし","始めて":"はじめて","拭く":"ふく","皿":"さら","渡す":"わたす","変わった":"かわった","無駄":"むだ","真剣":"しんけん","傷つける":"きずつける","変な":"へんな","選ぶ":"えらぶ","反応":"はんのう","変えた":"かえた","代わりに":"かわりに","一段と":"いちだんと","成功":"せいこう","否定":"ひてい","息":"いき","弾ませた":"はずませた","口紅":"くちべに","試して":"ためして","首":"くび","髪":"かみ","合います":"あいます","似合いそう":"にあいそう","渡した":"わたした","降りる":"おりる","日陰":"ひかげ","麦わら帽子":"むぎわらぼうし","海用":"うみよう","影":"かげ","眩しそう":"まぶしそう","本物":"ほんもの","落ち着く":"おちつく","裾":"すそ","染まって":"そまって","来れる":"これる","来れます":"これます","乗ろ":"のろ","沈んで":"しずんで","降り":"おり","行きましょう":"いきましょう","一枚":"いちまい","分け合い":"わけあい","遠く":"とおく","赤く":"あかく","始めている":"はじめている","優しさ":"やさしさ","返って":"かえって","荒かった":"あらかった","心から":"こころから","飲み物":"のみもの","借りたら":"かりたら","楽に":"らくに","安心":"あんしん","細めた":"ほそめた","額":"ひたい","拭った":"ぬぐった","確認":"かくにん","大きく":"おおきく","強引":"ごういん","触れても":"ふれても","住宅街":"じゅうたくがい","包んだ":"つつんだ","絡んだ":"からんだ","乗って":"のって","泳いで":"およいで","当てて":"あてて","見上げて":"みあげて","刺す":"さす","水槽":"すいそう","お願い":"おねがい","順番":"じゅんばん","合鍵":"あいかぎ","確かめて":"たしかめて","迷子":"まいご","驚いた":"おどろいた","伝わって":"つたわって","確かに":"たしかに","優しい":"やさしい","迷って":"まよって","驚き":"おどろき","伝える":"つたえる",
"会える":"あえる","会いたい":"あいたい","ぶつかり合った":"ぶつかりあった","似合う":"にあう","言い合おう":"いいあおう","番":"ばん","送って":"おくって","送り":"おくり","この子":"このこ","長く":"ながく","長さ":"ながさ","次":"つぎ","日々":"ひび","色々":"いろいろ","行けない":"いけない","行かない":"いかない","一行":"いちぎょう","待た":"また","待て":"まて","唇":"くちびる","伝わ":"つたわ","手伝":"てつだ","予定":"よてい","定位置":"ていいち","優し":"やさし","寂し":"さびし","肉じゃが":"にくじゃが","お肉":"おにく","食べ":"たべ","掴ま":"つかま","掴んで":"つかんで","用意":"ようい","付け":"つけ","盛り付け":"もりつけ","触れて":"ふれて","触れさせ":"ふれさせ","初めて":"はじめて","頷い":"うなずい","頷く":"うなずく","真っ赤":"まっか","真っ青":"まっさお","赤かった":"あかかった","包んで":"つつんで","大きかった":"おおきかった","大掃除":"おおそうじ","泣い":"ない","泣き":"なき","拍手":"はくしゅ","幸せ":"しあわせ","起こ":"おこ","起き上が":"おきあが","抱き":"だき","抱い":"だい","紙":"かみ","全部":"ぜんぶ","押して":"おして","払い":"はらい","払う":"はらう","来よう":"こよう","来ない":"こない","誕生日":"たんじょうび","火":"ひ","教え":"おしえ","願い":"ねがい","ご飯":"ごはん","邪魔":"じゃま","年越し":"としこし","年":"とし","届け":"とどけ","届か":"とどか","守":"まも","苦く":"にがく","苦し":"くるし","季節":"きせつ","探し":"さがし","撮って":"とって","自然":"しぜん","塩加減":"しおかげん","方法":"ほうほう","枕":"まくら","寒く":"さむく","柔らかい":"やわらかい","別の":"べつの","働":"はたら","時代":"じだい","愛する":"あいする","交互":"こうご","表情":"ひょうじょう","浮かんで":"うかんで","練習":"れんしゅう","覗き込み":"のぞきこみ","覆":"おお","祝福":"しゅくふく","花嫁":"はなよめ","済み":"ずみ","式":"しき","腕":"うで","添":"そ","紐":"ひも","組み":"くみ","恥ずかしそう":"はずかしそう","胸":"むね","心配性":"しんぱいしょう","書き":"かき","形":"かたち","用品":"ようひん","景色":"けしき","同士":"どうし","店員":"てんいん","瞬間":"しゅんかん","治":"なお","夢":"ゆめ","専用":"せんよう","隅":"すみ","眩し":"まぶし","毎回":"まいかい","裏":"うら","受け取":"うけと","迷う":"まよう","必ず":"かならず","確か":"たしか","反論":"はんろん","関係":"かんけい","遠慮":"えんりょ","褒美":"ほうび","橙色":"だいだいいろ","読み上げ":"よみあげ","材料":"ざいりょう","米袋":"こめぶくろ","段":"だん","載":"の","担当":"たんとう","献立":"こんだて","菓子":"かし","喜":"よろこ","歩幅":"ほはば","逆":"ぎゃく","吹き":"ふき","内容":"ないよう","冬":"ふゆ","乗る":"のる","棚":"たな","寝癖":"ねぐせ","寝顔":"ねがお","撫":"な","懐":"なつ","淹":"い","出汁":"だし","日常":"にちじょう","贈り物":"おくりもの","握って":"にぎって","任せる":"まかせる","楽そう":"らくそう","落ち着き":"おちつき","積み重ね":"つみかさね","怖か":"こわか","絵文字":"えもじ","引き":"ひき","喉":"のど","拭き":"ふき","お客さん":"おきゃくさん","三十分":"さんじゅっぷん","会釈":"えしゃく","端":"はし","謝罪":"しゃざい","機会":"きかい","直接":"ちょくせつ","焦":"あせ","希望":"きぼう","変わっ":"かわっ","進ん":"すすん","降っ":"ふっ",
"後ろ":"うしろ","三日後":"みっかご","一週間後":"いっしゅうかんご","後":"あと","冷め":"さめ","冷たく":"つめたく","悪かった":"わるかった","急が":"いそが","急か":"いそか","急ぎ":"いそぎ","急に":"きゅうに","閉ま":"しま","閉め":"しめ","閉じ":"とじ","頼もしい":"たのもしい","一日":"いちにち","一着":"いっちゃく","二着":"にちゃく","一回":"いっかい","出た":"でた","出そう":"でそう","出口":"でぐち","空にな":"からにな","空気":"くうき","空ける":"あける","晴れ空":"はれぞら","上げ":"あげ","上手":"じょうず","桜の柄":"さくらのがら","三人分":"さんにんぶん","一生分":"いっしょうぶん","送信":"そうしん","着く":"つく","着け":"つけ","目が覚めた":"めがさめた","重な":"かさな","重ね":"かさね","見開き":"みひらき","一度開いて":"いちどひらいて","合う":"あう","会い":"あい","十か月後":"じゅっかげつご","暮ら":"くら","感想":"かんそう","差し":"さし","拭け":"ふけ","柔らか":"やわらか","咳":"せき","押せ":"おせ","真っ暗":"まっくら","湯気":"ゆげ","送れ":"おくれ","怖さ":"こわさ","看病":"かんびょう","結んでいた":"むすんでいた","解いて":"ほどいて","解いた":"ほどいた","流れていた":"ながれていた","見えた":"みえた","照れちゃう":"てれちゃう","高校生":"こうこうせい","何度":"なんど","選んで":"えらんで","来月":"らいげつ","細めて":"ほそめて","解かれ":"ほどかれ","待ち遠しい":"まちどおしい","生まれて":"うまれて","入れて":"いれて","傷つけて":"きずつけて","空席":"くうせき","熱い":"あつい","熱く":"あつく","熱っぽ":"ねっぽ","小雨":"こさめ","小皿":"こざら","元気":"げんき","頼んだ":"たのんだ","下がった":"さがった","下げて":"さげて","下げた":"さげた","砂浜へ下りる":"すなはまへくだる","止んできた":"やんできた","見開いた":"みひらいた","横顔":"よこがお","焼き魚":"やきざかな","足取り":"あしどり","間があって":"まがあって","少なくとも":"すくなくとも","思い出":"おもいで","休日":"きゅうじつ","開いていた":"ひらいていた","少し開いて":"すこしあいて","帰省":"きせい","大人びて":"おとなびて","名残惜しそうに":"なごりおしそうに","記憶":"きおく","隠":"かく","隙間":"すきま","耳":"みみ","丸":"まる","照":"て","一瞬":"いっしゅん","固":"かた","方":"かた","男":"おとこ","壊":"こわ","張":"は","糸":"いと","堂々":"どうどう","驚":"おどろ","負担":"ふたん","対等":"たいとう","娘":"むすめ","幸せ":"しあわせ","本当":"ほんとう","同級生":"どうきゅうせい","母親":"ははおや","姉さん":"ねえさん","貼り紙":"はりがみ","住所":"じゅうしょ","出世":"しゅっせ","遅れる":"おくれる","病院":"びょういん","年齢":"ねんれい","若":"わか","偶然":"ぐうぜん","送":"おく","子":"こ","町":"まち","落":"お","動":"うご","比":"くら","黙":"だま","数":"すう","緩":"ゆる","体":"からだ","選":"えら"};
const FURI_KEYS=Object.keys(FURIGANA).sort((a,b)=>b.length-a.length);
function escHtml(t){return String(t).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]))}
function furiTokens(jp){
  if(!SETTINGS.furigana)return [...jp].map(c=>({h:escHtml(c)}));
  const toks=[];let i=0;
  while(i<jp.length){
    const k=FURI_KEYS.find(k=>jp.startsWith(k,i));
    if(k){toks.push({h:`<ruby>${escHtml(k)}<rt>${escHtml(FURIGANA[k])}</rt></ruby>`});i+=k.length}
    else{toks.push({h:escHtml(jp[i])});i++}
  }
  return toks;
}
function typeText(jp,id){
  clearInterval(typing); const jpEl=$("jp"),idEl=$("id");
  jpEl.innerHTML=""; idEl.textContent=""; idEl.classList.toggle("hidden",!state.showId);
  $("spriteWrap").classList.add("talking");
  const toks=furiTokens(jp);
  let k=0; typing=setInterval(()=>{k++;jpEl.innerHTML=toks.slice(0,k).map(t=>t.h).join("");
    if(k>=toks.length){clearInterval(typing);typing=null;idEl.textContent=id;
      $("spriteWrap").classList.remove("talking");scheduleAuto()}},Math.max(4,64-SETTINGS.textSpeed*.6));
}
function haptic(pattern){ if(SETTINGS.haptic&&navigator.vibrate)navigator.vibrate(pattern) }
function playFx(fx){
  haptic({shake:[34,36,34],"shake-soft":[20,30,16],flash:26,heartbeat:[42,64,42,180,42,64,42],
          warm:14,sparkle:[10,46,10],cold:0}[fx]||0);
  const stage=$("stage"),ov=$("fxOverlay");
  if(fx==="shake"||fx==="shake-soft"){
    stage.classList.remove("fx-shake","fx-shake-soft");void stage.offsetWidth;
    stage.classList.add(fx==="shake"?"fx-shake":"fx-shake-soft");
    setTimeout(()=>stage.classList.remove("fx-shake","fx-shake-soft"),520);
  }else{
    ov.className="";void ov.offsetWidth;ov.className=fx;
    setTimeout(()=>ov.className="",2600);
  }
}
let curBg=null,curAmb=null,curBgm=null,sceneBgm=null,pendingBgm=null,cgLockUntil=0,eyeToken=0,suppressBacklog=false,curCg=null;
let eyeHold=false,pendingVoice=null,pendingFx=null,pendingSfx=null;
function applyScene(n){
  const eye=!!(n.eyecatch&&!skipOn);
  if(soundOn&&state.started&&!pendingBgm&&!eye){if(bgm&&bgm.paused&&curBgm)bgm.play().catch(()=>{});
    if(rain&&rain.paused&&curAmb&&curAmb!=="none")rain.play().catch(()=>{})}
  if(!n.bg&&n.expr){const m={"pantai-":"pantaiBg","yukata-":"festivalBg","akuarium-":"akuariumBg","roomwear-":"ruangSantai"};
    for(const k in m)if(n.expr.startsWith(k)){
      /* auto-bg hanya saat pindah scene; jangan nyelonong di tengah scene lain */
      if(n.eyecatch||!curBg||Object.values(m).includes(curBg))n={...n,bg:m[k]};
      break}}
  if(n.bg&&n.bg!==curBg&&ASSETS.bgs&&ASSETS.bgs[n.bg]){curBg=n.bg;$("bgImg").src=ASSETS.bgs[n.bg]}
  if(n.amb&&n.amb!==curAmb){
    if(n.amb==="none"){curAmb="none";if(rain)rain.pause()}
    else if(ASSETS.ambs&&ASSETS.ambs[n.amb]){curAmb=n.amb;
      if(rain){rain.src=ASSETS.ambs[n.amb];rain.loop=true;rain.volume=ambVolume();
        if(soundOn&&state.started&&!eye)rain.play().catch(()=>{})}}}
  if(n.bgm&&ASSETS.bgms&&ASSETS.bgms[n.bgm])sceneBgm=n.bgm;
  if(eye){const want=(n.bgm&&ASSETS.bgms&&ASSETS.bgms[n.bgm])?n.bgm:(sceneBgm||curBgm);
    if(want&&want===curBgm){pendingBgm=null} /* tema sama: jangan restart */
    else{pendingBgm=want;if(pendingBgm)curBgm=pendingBgm;
      [bgm,bgmAlt].forEach(a=>{if(a){clearInterval(a._fade);a.pause()}})}
    if(rain)rain.pause(); /* ambience scene baru ditahan selama eyecatch */
  }
  else if(n.bgm&&n.bgm!==curBgm&&ASSETS.bgms&&ASSETS.bgms[n.bgm]){curBgm=n.bgm;switchBgm(n.bgm)}
}
const GALLERY=[
 {id:"cg01",route:"common",jp:"雨宿りの隣",cap:"Di Sebelahku Saat Berteduh",img:()=>ASSETS.cg},
 {id:"title",route:"common",jp:"雨の日の彼女",cap:"Dia di Hari Hujan",img:()=>ASSETS.title},
 {id:"titleManja",route:"romance",jp:"甘えた顔",cap:"Wajah Manja",img:()=>ASSETS.titles&&ASSETS.titles.manja},
 {id:"titleMama",route:"mama",jp:"おかえり",cap:"Selamat Datang Pulang",img:()=>ASSETS.titles&&ASSETS.titles.mama},
 {id:"titleDistant",route:"bad",jp:"遠い背中",cap:"Punggung yang Menjauh",img:()=>ASSETS.titles&&ASSETS.titles.distant},
 {id:"sepayung",route:"common",jp:"一つの傘",cap:"Satu Payung Berdua",img:()=>ASSETS.cgs&&ASSETS.cgs.sepayung},
 {id:"pantai",route:"romance",jp:"夏の海",cap:"Laut Musim Panas",img:()=>ASSETS.cgs&&ASSETS.cgs.pantai},
 {id:"scene1",route:"common",jp:"雨を見上げる彼女",cap:"Dia Memandangi Hujan",img:()=>ASSETS.cgs&&ASSETS.cgs.scene1},
 {id:"renovasi",route:"common",jp:"改装中の席",cap:"Kursi Saat Renovasi",img:()=>ASSETS.cgs&&ASSETS.cgs.renovasi},
 {id:"makanMalam",route:"common",jp:"初めての夕ごはん",cap:"Makan Malam Pertama",img:()=>ASSETS.cgs&&ASSETS.cgs.makanMalam},
 {id:"sambutApron",route:"common",jp:"玄関のエプロン",cap:"Sambutan Celemek di Pintu",img:()=>ASSETS.cgs&&ASSETS.cgs.sambutApron},
 {id:"nasiPipi",route:"common",jp:"ほっぺのごはん",cap:"Nasi di Pipi",img:()=>ASSETS.cgs&&ASSETS.cgs.nasiPipi},
 {id:"pengakuan",route:"romance",jp:"隣から、隣へ",cap:"Dari Kursi Sebelah, Menjadi Kekasih",img:()=>ASSETS.cgs&&ASSETS.cgs.pengakuan},
 {id:"dirawatBubur",route:"mama",jp:"お粥と毛布",cap:"Dirawat — Bubur dan Selimut",img:()=>ASSETS.cgs&&ASSETS.cgs.dirawatBubur},
 {id:"keluarga",route:"mama",jp:"合鍵",cap:"Kunci Cadangan Keluarga",img:()=>ASSETS.cgs&&ASSETS.cgs.keluarga},
 {id:"kursiKosong",route:"bad",jp:"空いた席",cap:"Bad End — Kursi Kosong",img:()=>ASSETS.cgs&&ASSETS.cgs.kursiKosong},
{id:"festival",route:"romance",jp:"夏祭りの浴衣",cap:"Yukata Festival Musim Panas",img:()=>ASSETS.cgs&&ASSETS.cgs.festival},
{id:"hanabi",route:"romance",jp:"花火の横顔",cap:"Hanabi — Wajah Sampingnya",img:()=>ASSETS.cgs&&ASSETS.cgs.hanabi},
{id:"deptStore",route:"romance",jp:"デパートの休日",cap:"Kencan Department Store",img:()=>ASSETS.cgs&&ASSETS.cgs.deptStore},
 {id:"genggamTangan",route:"romance",jp:"初めての手",cap:"Genggam Tangan Pertama",img:()=>ASSETS.cgs&&ASSETS.cgs.genggamTangan},
 {id:"akuarium",route:"romance",jp:"水族館デート",cap:"Kencan Akuarium",img:()=>ASSETS.cgs&&ASSETS.cgs.akuarium},
 {id:"rambutTerurai",route:"romance",jp:"解いた髪",cap:"Rambut Terurai — Pertama Kali Melihatnya",img:()=>ASSETS.cgs&&ASSETS.cgs.rambutTerurai},
 {id:"ciumanPertama",route:"romance",jp:"初めてのちゅっ",cap:"Ciuman Pertama",img:()=>ASSETS.cgs&&ASSETS.cgs.ciumanPertama},
 {id:"lamaran",route:"romance",jp:"隣の席で",cap:"Lamaran di Kursi Sebelah",img:()=>ASSETS.cgs&&ASSETS.cgs.lamaran},
 {id:"pernikahan",route:"romance",jp:"結婚式",cap:"Pernikahan",img:()=>ASSETS.cgs&&ASSETS.cgs.pernikahan},
 {id:"pagiDapur",route:"romance",jp:"朝の台所",cap:"Pagi di Dapur — Tangan di Bahu",img:()=>ASSETS.cgs&&ASSETS.cgs.pagiDapur},
 {id:"kabarHamil",route:"romance",jp:"赤ちゃん",cap:"Bayi Kami",img:()=>ASSETS.cgs&&ASSETS.cgs.kabarHamil},
 {id:"keluargaBayi",route:"romance",jp:"三人の席",cap:"Keluarga Bertiga di Kafe",img:()=>ASSETS.cgs&&ASSETS.cgs.keluargaBayi},
 {id:"resepsi",route:"romance",jp:"披露宴",cap:"Resepsi — Yui Menangis Bahagia",img:()=>ASSETS.cgs&&ASSETS.cgs.resepsi},
 {id:"ketemuYui",route:"romance",jp:"娘への紹介",cap:"Bertemu Yui — Restu Anak",img:()=>ASSETS.cgs&&ASSETS.cgs.ketemuYui},
 {id:"pesanTerhapus",route:"bad",jp:"送れなかった言葉",cap:"Bad End — Pesan yang Nggak Terkirim",img:()=>ASSETS.cgs&&ASSETS.cgs.pesanTerhapus},
 {id:"makanBertiga",route:"mama",jp:"三人の夕ごはん",cap:"Makan Bertiga — Yui Pulang",img:()=>ASSETS.cgs&&ASSETS.cgs.makanBertiga},
 {id:"ultahMama",route:"mama",jp:"小さな誕生日",cap:"Ulang Tahun Kecil",img:()=>ASSETS.cgs&&ASSETS.cgs.ultahMama},
 {id:"albumMama",route:"mama",jp:"古いアルバム",cap:"Album Lama",img:()=>ASSETS.cgs&&ASSETS.cgs.albumMama},
 {id:"kafeSemi",route:"mama",jp:"春の隣の席",cap:"Kursi Sebelah Musim Semi",img:()=>ASSETS.cgs&&ASSETS.cgs.kafeSemi},
 {id:"kencanGerbang",route:"romance",jp:"改札の前で",cap:"Kencan — Menunggu di Gerbang Tiket",img:()=>ASSETS.cgs&&ASSETS.cgs.kencanGerbang},
 {id:"sakit",route:"romance",jp:"熱の夜",cap:"Merawatnya Saat Demam",img:()=>ASSETS.cgs&&ASSETS.cgs.sakit},
 {id:"sepayungPulang",route:"romance",jp:"帰りの一つの傘",cap:"Pulang Sepayung Setelah Pengakuan",img:()=>ASSETS.cgs&&ASSETS.cgs.sepayungPulang},
 {id:"yuiClose",route:"romance",jp:"結衣のからかい",cap:"Yui Menggoda — Titip Mama Ya",img:()=>ASSETS.cgs&&ASSETS.cgs.yuiClose},
 {id:"jealousy",route:"romance",jp:"一番じゃなくなる怖さ",cap:"Cemburu — Takut Bukan yang Terpenting",img:()=>ASSETS.cgs&&ASSETS.cgs.jealousy},
 {id:"pagiMiso",route:"romance",jp:"味噌汁の朝",cap:"Pagi Sup Miso Setelah Menginap",img:()=>ASSETS.cgs&&ASSETS.cgs.pagiMiso},
 {id:"belanjaBayi",route:"romance",jp:"小さな帽子",cap:"Belanja Bayi — Topi Kecil",img:()=>ASSETS.cgs&&ASSETS.cgs.belanjaBayi},
 {id:"mamaSakit",route:"mama",jp:"順番に看病",cap:"Giliran Merawat Mama",img:()=>ASSETS.cgs&&ASSETS.cgs.mamaSakit},
 {id:"sandalMama",route:"mama",jp:"私のスリッパ",cap:"Sandal Khusus di Pintu Masuk",img:()=>ASSETS.cgs&&ASSETS.cgs.sandalMama},
 {id:"epilogMama",route:"mama",jp:"一年後の席",cap:"Epilog Mama — Satu Tahun Kemudian",img:()=>ASSETS.cgs&&ASSETS.cgs.epilogMama},
 {id:"badTas",route:"bad",jp:"バッグの壁",cap:"Bad End — Tas di Kursi Sebelah",img:()=>ASSETS.cgs&&ASSETS.cgs.badTas},
 {id:"mamaPuding",route:"mama",jp:"プリンの紙袋",cap:"Puding di Kursi Sebelah",img:()=>ASSETS.cgs&&ASSETS.cgs.mamaPuding},
 {id:"mamaBelanja",route:"mama",jp:"買い物リスト",cap:"Belanja Bareng — Daftar Puding",img:()=>ASSETS.cgs&&ASSETS.cgs.mamaBelanja},
 {id:"mamaSoba",route:"mama",jp:"年越しそば",cap:"Soba Malam Tahun Baru",img:()=>ASSETS.cgs&&ASSETS.cgs.mamaSoba},
 {id:"mamaPulih",route:"mama",jp:"順番の夕ごはん",cap:"Makan Malam Giliran — Dia Pulih",img:()=>ASSETS.cgs&&ASSETS.cgs.mamaPulih},
 {id:"mamaTraktir",route:"mama",jp:"ごちそうの日",cap:"Hari Traktir — Hojicha dan Puding",img:()=>ASSETS.cgs&&ASSETS.cgs.mamaTraktir},
 {id:"mamaMutasi",route:"mama",jp:"転勤の話",cap:"Mutasi — Memilih Tempat Pulang",img:()=>ASSETS.cgs&&ASSETS.cgs.mamaMutasi},
 {id:"badMintaMaaf",route:"bad",jp:"頭を下げて",cap:"Bad End — Minta Maaf dari Jauh",img:()=>ASSETS.cgs&&ASSETS.cgs.badMintaMaaf}];
const galleryUnlocked=new Set();
function unlocked(){try{(JSON.parse(localStorage.getItem("vn-gahamama-gallery")||"[]")||[])
    .forEach(id=>galleryUnlocked.add(id))}catch(e){}
  return [...galleryUnlocked]}
function persistGallery(){try{localStorage.setItem("vn-gahamama-gallery",
  JSON.stringify([...galleryUnlocked]))}catch(e){}}
function unlockCg(id){if(!id)return;unlocked();
  if(!galleryUnlocked.has(id)){galleryUnlocked.add(id);persistGallery();
    toast("ギャラリーに追加 · CG masuk galeri")}}
/* Unlock retroaktif STRICT: hanya bukti node/rute yang persis.
   - readKeys label+offset (bukan indeks mentah readSet yang bisa geser antar-build)
   - backlog save: rute save harus cocok dengan rute CG, teks JP+ID persis,
     nama pembicara persis, dan ada konteks node tetangga yang cocok.
     Teks duplikat lintas rute (mis. baris mamaMutasi) tidak lagi membuka CG.
   - posisi autosave: label+offset+teks JP persis, bukan indeks mentah.
   Migrasi gallery-v2 membuang unlock lama yang tidak punya bukti strict,
   jadi CG Mama palsu yang sudah terlanjur tersimpan terkunci lagi. */
function syncGalleryUnlocks(){
  const evidence=new Set(["title"]);
  const cgIdOf=n=>n.cg===true?"cg01":n.cg;
  const routeOfCg=id=>(GALLERY.find(g=>g.id===id)||{}).route||"common";
  const routeAllows=(cgRoute,saveRoute)=>cgRoute==="common"||
    (cgRoute==="romance"&&saveRoute==="routeRomance")||
    (cgRoute==="mama"&&saveRoute==="routeMama")||
    (cgRoute==="bad"&&(saveRoute==="routeBad"||saveRoute==="routeReconcile"));
  const inRouteSegment=(i,cgRoute)=>{
    if(cgRoute==="mama")return i>=byLabel.routeMama&&i<byLabel.routeBad;
    if(cgRoute==="bad")return i>=byLabel.routeBad;
    return true};
  readKeys.forEach(k=>{
    const bar=k.indexOf("|");if(bar<0)return; /* kunci lama tanpa teks: tidak jadi bukti */
    const m=/^(.+)\+(\d+)$/.exec(k.slice(0,bar)),jp=k.slice(bar+1);
    if(!m||byLabel[m[1]]==null)return;
    const i=byLabel[m[1]]+Number(m[2]),n=N[i];
    if(n&&n.cg&&n.jp===jp&&inRouteSegment(i,routeOfCg(cgIdOf(n))))evidence.add(cgIdOf(n));
  });
  const cgByJp={};N.forEach((n,i)=>{if(n.cg&&n.jp)(cgByJp[n.jp]=cgByJp[n.jp]||[]).push(i)});
  const scanSave=d=>{
    if(!d||!Array.isArray(d.backlog))return;
    const saveRoute=(d.meta&&d.meta.route)||(d.state&&d.state.route)||"";
    if(saveRoute==="routeRomance")evidence.add("titleManja");
    else if(saveRoute==="routeMama")evidence.add("titleMama");
    else if(saveRoute==="routeBad"||saveRoute==="routeReconcile")evidence.add("titleDistant");
    d.backlog.forEach((b,idx)=>{
      if(!b||!b.jp||b.name==="▶")return;
      (cgByJp[b.jp]||[]).forEach(i=>{const n=N[i];
        if(!n.cg||n.jp!==b.jp)return;
        if(b.id&&n.id&&b.id!==n.id)return;
        const id=cgIdOf(n),cgRoute=routeOfCg(id);
        if(!routeAllows(cgRoute,saveRoute)||!inRouteSegment(i,cgRoute))return;
        if(n.name){if(b.name!==n.name)return}
        else if(b.name&&!(n.jp.trim().startsWith("「")&&!n.quote))return;
        let context=false;
        for(let j=Math.max(0,idx-2);j<=Math.min(d.backlog.length-1,idx+2)&&!context;j++){
          if(j===idx||!d.backlog[j]||!d.backlog[j].jp)continue;
          for(let q=Math.max(0,i-2);q<=Math.min(N.length-1,i+2);q++){
            if(q!==i&&N[q]&&N[q].jp===d.backlog[j].jp&&
               (!d.backlog[j].id||!N[q].id||d.backlog[j].id===N[q].id)){context=true;break}
          }
        }
        if(context)evidence.add(id);
      });
    });
  };
  try{scanSave(JSON.parse(localStorage.getItem("vn-gahamama-auto")||"null"))}catch(e){}
  for(let k=1;k<=30;k++){
    try{scanSave(JSON.parse(localStorage.getItem("vn-gahamama-slot"+k)||"null"))}catch(e){}
  }
  try{
    const d=JSON.parse(localStorage.getItem("vn-gahamama-auto")||"null");
    if(d){
      const saveRoute=(d.meta&&d.meta.route)||(d.state&&d.state.route)||"";
      if(d.meta&&d.meta.label&&byLabel[d.meta.label]!=null){
        const i=byLabel[d.meta.label]+(d.meta.offset||0),n=N[i];
        if(n&&n.cg&&d.meta.jp===n.jp&&routeAllows(routeOfCg(cgIdOf(n)),saveRoute)&&
           inRouteSegment(i,routeOfCg(cgIdOf(n))))evidence.add(cgIdOf(n));
      }
    }
  }catch(e){}
  unlocked();
  let changed=false;
  if(localStorage.getItem("vn-gahamama-gallery-v3")!=="1"){
    /* migrasi v3: intersect unlock tersimpan dengan bukti strict,
       unlock palsu (title-variant dari threshold) terkunci lagi */
    galleryUnlocked.clear();
    evidence.forEach(id=>galleryUnlocked.add(id));
    try{localStorage.setItem("vn-gahamama-gallery-v3","1")}catch(e){}
    changed=true;
  }else{
    evidence.forEach(id=>{
      if(!galleryUnlocked.has(id)){galleryUnlocked.add(id);changed=true}});
    /* title-variant yang sudah dibuka exitToTitle menetap (bukti rute pernah dicapai) */
  }
  if(changed)persistGallery();
  return [...galleryUnlocked];
}
syncGalleryUnlocks();
let galPage=1,galFilter="all";
const GAL_PER_PAGE=6;
const GAL_ROUTES=[["all","🌸","すべて","Semua"],["common","☔","共通","Umum"],
  ["romance","❤","恋愛","Romance"],["mama","🏠","ママ","Mama"],["bad","💔","バッドエンド","Bad End"]];
function galRouteMeta(r){return GAL_ROUTES.find(x=>x[0]===r)||GAL_ROUTES[0]}
function galItems(){return galFilter==="all"?GALLERY:GALLERY.filter(g=>g.route===galFilter)}
function galPages(){return Math.max(1,Math.ceil(galItems().length/GAL_PER_PAGE))}
function renderGalFilters(u){const box=$("galFilters");box.innerHTML="";
  GAL_ROUTES.forEach(([r,icon,jp,id])=>{
    const items=r==="all"?GALLERY:GALLERY.filter(g=>g.route===r);
    const open=items.filter(g=>u.includes(g.id)).length;
    const b=document.createElement("button");
    b.dataset.route=r;b.className=r===galFilter?"on":"";
    b.setAttribute("aria-pressed",r===galFilter?"true":"false");
    b.textContent=uiText(jp,id);
    b.onclick=()=>openGallery(1,r);
    box.appendChild(b);
  });
}
function renderGalPager(){const pages=galPages();
  $("btnGalPrev").disabled=galPage<=1;
  $("btnGalNext").disabled=galPage>=pages;
  $("galPageLabel").textContent="Page "+galPage+" / "+pages;
  const nums=$("galPageNums");nums.innerHTML="";
  for(let pg=1;pg<=pages;pg++){
    const nb=document.createElement("button");nb.textContent=pg;
    nb.className=pg===galPage?"on":"";
    nb.setAttribute("aria-label",uiText("ページ ","Halaman ")+pg);
    if(pg===galPage)nb.setAttribute("aria-current","page");
    nb.onclick=()=>openGallery(pg);
    nums.appendChild(nb);
  }
}
function openGallery(page,filter){const u=syncGalleryUnlocks();const grid=$("galGrid");grid.innerHTML="";
  if(filter)galFilter=filter;
  if(page)galPage=page;
  galPage=Math.max(1,Math.min(galPages(),galPage));
  const items=galItems(),meta=galRouteMeta(galFilter);
  $("galCount").textContent=galFilter==="all"
    ?GALLERY.filter(g=>u.includes(g.id)).length+" / "+GALLERY.length+uiText(" 解放済み"," terbuka")
    :uiText(meta[2],meta[3]).toUpperCase()+" "+items.filter(g=>u.includes(g.id)).length+"/"+items.length;
  renderGalFilters(u);
  items.slice((galPage-1)*GAL_PER_PAGE,galPage*GAL_PER_PAGE)
    .forEach(g=>{const open=u.includes(g.id);const d=document.createElement("div");
    d.className="galItem"+(open?"":" locked");
    const rm=galRouteMeta(g.route);
    const capTitle=open?cardText(furiTokens(g.jp).map(t=>t.h).join(""),escHtml(g.cap)):"？？？";
    const capSub="❤ "+cardText(rm[2],rm[3]).toUpperCase()+(open?"":" · "+cardText("ロック中","Terkunci"));
    d.innerHTML=(open?`<img src="${g.img()||""}">`:`<div class="galLocked">？</div>`)+`<div class="galCap">${capTitle}<small>${capSub}</small></div>`;
    if(open)d.onclick=()=>{$("galImg").src=g.img();$("galCap").innerHTML=cardText(furiTokens(g.jp).map(t=>t.h).join(""),escHtml(g.cap));$("galView").classList.remove("hidden")};
    grid.appendChild(d)});
  renderGalPager();
  $("gallery").classList.remove("hidden")}
$("btnGalPrev").onclick=()=>{if(galPage>1)openGallery(galPage-1)};
$("btnGalNext").onclick=()=>{if(galPage<galPages())openGallery(galPage+1)};
function playNodeSfx(kind){if(!soundOn||!kind)return;
  if(kind.startsWith("synth:")){sfx(kind.slice(6));return}
  if(ASSETS.voices&&ASSETS.voices[kind]){const sa=new Audio(ASSETS.voices[kind]);
    sa.volume=SETTINGS.ambVol/100;sa.play().catch(()=>{})}}
const VOICE_TOKEN={"ehehe":"えへへ","fufu":"ふふ","mou":"もう","nee-nee":"ねえ","nee-hikigaya":"ねえ",
 "ara-hikigaya":"あら","ara-ara":"あらあら","daijoubu":"大丈夫","arigatou":"ありがとう",
 "gomenne":"ごめん","honto":"ほんと","suki":"好き","daisuki":"大好き","ohayo":"おはよう",
 "okaeri":"おかえり","oyasumi":"おやすみ","mata-ne":"じゃあね","ashita":"明日も雨らしいよ","vo-hamil":"赤ちゃん、できたの。私たちの、赤ちゃん","vo-zutto":"ずっと、だよ？　私、負担にならない？","vo-beban":"誰かの負担になるのが怖くて","vo-ichiban":"一番じゃなくなるのが、少し怖いの","vo-yakusoku":"約束ね。隣の席、空けておく","vo-tetangga":"近所の人にも、頼っていいんだね","vo-tolak":"それは、ダメ。お願いされると、苦しくなる","vo-mama":"家族みたいに、帰ってきていい場所にしたいの","tonari":"隣",
 "ii-yo":"いいよ","eh":"え","un":"うん","chuu":"ちゅ","te-tsunaide":"手つないで",
 "itterasshai":"いってらっしゃい","sugoi":"すごい","amayadori":"雨宿り","tadaima":"ただいま",
 "otsukaresama":"おつかれさま","makasete":"まかせて","ganbatte":"がんばって","sou-nanda":"そうなんだ",
 "sou-yo":"そうよ","yatta":"やった","zannen":"ざんねん","maa":"まあ",
 "yoshi-yoshi":"よしよし","ii-ko":"いい子","muri-shinaide":"無理しないで","kocchi-oide":"こっち",
 "erai-ne":"えらい","soba-ni-iru":"ここにいる","un-un":"うん","gyuu":"ぎゅ","ufufu":"うふふ","ara":"あら","nee":"ねえ","mou-only":"もう"};
function voiceDelay(n){const tok=VOICE_TOKEN[n.voice],jp=n.jp||"";
  if(!tok||!jp)return 300;const idx=jp.indexOf(tok);if(idx<=0)return 300;
  return Math.min(2200,300+(idx/Math.max(1,jp.length))*Math.min(1800,jp.length*45))}
function show(i){
  state.i=i; const n=N[i]; if(!n)return;
  if(n.routeDecision){
    let route="routeBad";
    /* Rebalance 2026-12-13: simulasi 19.683 kombinasi pilihan common.
       Lama: Romance 13,4% · Mama 0,4% · Bad 86,2% (Mama nyaris mustahil).
       Baru: Romance 33,2% · Mama 24,7% · Bad 42,2%.
       Maksa 4x+ tetap Bad; keterbukaan kuat (open>=4) masuk Mama sebelum
       Romance karena pilihan open juga menaikkan love; sisanya Romance
       kalau hangat (love>=4), Mama kalau terbuka (open>=2). */
    if(state.force<4){
      if(state.open>=4&&state.trust>=0)route="routeMama";
      else if(state.love>=4&&state.trust>=-1)route="routeRomance";
      else if(state.open>=2&&state.trust>=0)route="routeMama";
    }
    state.route=route;show(byLabel[route]);return}
  if(n.routeSet)state.route=n.routeSet;
  if(n.end){suppressBacklog=false;endGame();return}
  if(n.choice){suppressBacklog=false;showChoices(n);return}
  $("choices").classList.remove("show");
  if(n.eyecatch&&!skipOn){$("eyeJp").innerHTML=furiTokens(n.eyecatch).map(t=>t.h).join("");$("eyeId").textContent=n.eyecatchId||"";
    const ec=$("eyecatch");ec.classList.add("show");$("dialog").style.visibility="hidden";
    const tok=++eyeToken;eyeHold=true;
    const dismissEye=()=>{if(tok!==eyeToken||!ec.classList.contains("show"))return;ec.classList.remove("show");ec.onclick=null;$("dialog").style.visibility="";
      eyeHold=false;
      const cgEl=$("cgImg");cgEl.style.transition="none";cgEl.style.opacity=cgEl.classList.contains("show")?"1":"0";
      requestAnimationFrame(()=>{cgEl.style.transition="";cgEl.style.opacity=""});
      if(pendingBgm){const pb=pendingBgm;pendingBgm=null;curBgm=pb;switchBgm(pb,false,true)}
      else if(soundOn&&bgm&&bgm.paused&&curBgm)bgm.play().catch(()=>{});
      if(soundOn&&rain&&rain.paused&&curAmb&&curAmb!=="none")rain.play().catch(()=>{});
      if(pendingFx){playFx(pendingFx);pendingFx=null}
      if(pendingSfx){playNodeSfx(pendingSfx);pendingSfx=null}
      if(pendingVoice){const pv=pendingVoice;pendingVoice=null;
        voiceTimer=setTimeout(()=>playVoice(pv.name),pv.delay)}
      scheduleAuto()};
    ec.onclick=dismissEye;setTimeout(dismissEye,4000)}
  applyScene(n);
  curWasRead=isRead(i);markRead(i);
  if(n.cg){const cgId=n.cg===true?"cg01":n.cg;
    const cgSrc=ASSETS.cgs&&ASSETS.cgs[cgId];if(cgSrc)unlockCg(cgId);
    if(cgSrc){$("cgImg").src=cgSrc;$("cgImg").classList.add("show");
      if(curCg!==cgId){cgLockUntil=Date.now()+1200;
        if(!["sakit","badTas","badMintaMaaf","pesanTerhapus","kursiKosong","jealousy"].includes(cgId))sfx("bell")}curCg=cgId}
    else{$("cgImg").classList.remove("show");curCg=null}}
  else{$("cgImg").classList.remove("show");curCg=null}
  if(n.fx&&!skipOn){if(eyeHold)pendingFx=n.fx;else playFx(n.fx)}
  if(n.sfx&&!skipOn){if(eyeHold)pendingSfx=n.sfx;else playNodeSfx(n.sfx)}
  clearTimeout(voiceTimer);
  if(n.voice&&!skipOn){const delay=voiceDelay(n);
    if(eyeHold)pendingVoice={name:n.voice,delay};
    else voiceTimer=setTimeout(()=>playVoice(n.voice),delay)}
  if(n.hideSprite)$("spriteWrap").classList.add("hidden");
  else if(n.expr)setExpr(n.expr);
  $("name").innerHTML=n.name?(n.name==="比企谷さん"?(SETTINGS.furigana&&state.playerJp==="比企谷"?`<ruby>${escHtml(state.playerJp)}<rt>ひきがや</rt></ruby>さん`:escHtml(state.playerJp)+"さん"):n.name==="由比ヶ浜さん"
    ?(SETTINGS.furigana?'<ruby>由比ヶ浜<rt>ゆいがはま</rt></ruby>さん':'由比ヶ浜さん')
    :n.name):"";
  const isMc=!n.name&&!n.quote&&(n.jp||"").trim().startsWith("「");if(isMc)$("name").textContent=state.playerJp||"比企谷";$("dialog").classList.toggle("narration",!n.name&&!isMc);
  typeText(pname(n.jp||""),pname(n.id||""));
  if(!suppressBacklog)backlog.push({name:n.name||(isMc?state.playerJp:""),jp:pname(n.jp),id:pname(n.id)});
  suppressBacklog=false;
  save("auto");
  preloadNext(i);
}
function preloadNext(i){
  const nx=N[i+1];if(!nx)return;
  const srcs=[];
  if(nx.bg&&ASSETS.bgs&&ASSETS.bgs[nx.bg])srcs.push(ASSETS.bgs[nx.bg]);
  if(nx.cg){const id=nx.cg===true?"cg01":nx.cg;if(ASSETS.cgs&&ASSETS.cgs[id])srcs.push(ASSETS.cgs[id])}
  if(nx.expr&&ASSETS.sprites&&ASSETS.sprites[nx.expr])srcs.push(ASSETS.sprites[nx.expr]);
  srcs.forEach(src=>{const im=new Image();im.src=src});
}
function showChoices(n){stopVoice();
  if(!$("jp").textContent.trim()){const last=[...backlog].reverse().find(r=>r&&r.jp&&r.name!=="▶");
    if(last){$("name").textContent=last.name||"";
      $("jp").innerHTML=furiTokens(last.jp).map(t=>t.h).join("");
      $("id").textContent=state.showId?(last.id||""):"";
      $("dialog").classList.toggle("narration",!last.name)}}
  const box=$("choices");box.innerHTML="";box.dataset.done="";box.classList.add("show");
  [...n.choice].sort(()=>Math.random()-.5).forEach(c=>{
    const b=document.createElement("button");b.className="choice";
    b.innerHTML=`<div class="cjp"></div><div class="cid"></div>`;
    b.querySelector(".cjp").innerHTML=furiTokens(pname(c.jp)).map(t=>t.h).join("");
    b.querySelector(".cid").textContent=state.showId?pname(c.id):"";
    b.onmouseenter=()=>sfx("blip");
    b.onclick=()=>{ if(box.dataset.done)return;box.dataset.done=1;stopVoice();sfx("select"); haptic(12);
      const fx=c.fx||{};
      if(fx.love){state.love+=fx.love;meters("meterLove",fx.love);haptic(fx.love>0?[18,42,18]:[26,30,26]);if(fx.love>0)setTimeout(()=>sfx("chime"),180)}
      if(fx.trust){state.trust+=fx.trust;meters("meterTrust",fx.trust);haptic(fx.trust>0?14:[24,28,24])}
      if(fx.open)state.open+=fx.open;
      if(fx.force)state.force+=fx.force;
      /* maksa berkali-kali menggerus kepercayaan */
      if(state.force>=2&&fx.force){state.trust-=1;meters("meterTrust")}
      backlog.push({name:"▶",jp:pname(c.jp),id:pname(c.id)});
      box.classList.remove("show");
      show(byLabel[c.goto]);
    };
    box.appendChild(b);
  });
}
function runSkip(){
  if(!skipOn)return;
  if(!state.started||$("choices").classList.contains("show")){stopSkip();return}
  const n=N[state.i];if(!n){stopSkip();return}
  if(!curWasRead){stopSkip("ここから未読 · Dari sini belum terbaca");return}
  const ni=n.goto?byLabel[n.goto]:state.i+1, nn=N[ni];
  if(!nn){stopSkip();return}
  show(ni);
  if(nn.choice){stopSkip("選択肢 · Berhenti di pilihan");return}
  if(nn.end||nn.routeDecision){stopSkip();return}
  if(!curWasRead){stopSkip("ここから未読 · Dari sini belum terbaca");return}
  skipTimer=setTimeout(runSkip,45);
}
function modalOpen(){return $("slots").classList.contains("show")||
  $("settings").style.display==="block"||$("backlog").classList.contains("show")||
  !$("gallery").classList.contains("hidden")||!$("music").classList.contains("hidden")||
  !$("nameModal").classList.contains("hidden")||
  !$("endScreen").classList.contains("hidden")}
function rerenderActive(){
  const n=N[state.i];if(!n||!state.started)return;
  if(n.choice){showChoices(n);return}
  if(n.jp){clearInterval(typing);typing=null;
    $("jp").innerHTML=furiTokens(pname(n.jp)).map(t=>t.h).join("");
    $("id").textContent=state.showId?pname(n.id||""):"";
    $("spriteWrap").classList.remove("talking")}
  if(n.eyecatch&&$("eyecatch").classList.contains("show")){
    $("eyeJp").innerHTML=furiTokens(n.eyecatch).map(t=>t.h).join("");
    $("eyeId").textContent=n.eyecatchId||""}
}
function advance(){
  if(!document.body.classList.contains("playing")||modalOpen())return;
  if($("eyecatch").classList.contains("show"))return;
  if(Date.now()<cgLockUntil){scheduleAuto();return}
  if(skipOn){stopSkip();return}
  if(!state.started||$("choices").classList.contains("show")){scheduleAuto();return}
  if(typing){ /* selesaikan ketikan dulu */
    clearInterval(typing);typing=null;const n=N[state.i];
    $("jp").innerHTML=furiTokens(pname(n.jp)).map(t=>t.h).join("");
    $("id").textContent=state.showId?pname(n.id):"";scheduleAuto();
    $("spriteWrap").classList.remove("talking");return;
  }
  const n=N[state.i];stopVoice();
  show(n.goto?byLabel[n.goto]:state.i+1);
}
function endGame(){
  document.body.classList.add("ended");
  state.started=false;autoOn=false;$("btnAuto").classList.remove("on");clearTimeout(autoTimer);stopSkip();stopVoice();
  clearInterval(typing);typing=null;
  $("dialog").style.display="none";$("choices").classList.remove("show");
  let feel;
  if(state.route==="routeRomance")feel="隣の席は、もう偶然ではなかった。\nKursi sebelah itu bukan lagi kebetulan.";
  else if(state.route==="routeMama")feel="疲れた日に帰る場所が、一つ増えた。\nTempat pulang saat lelah bertambah satu.";
  else if(state.route==="routeReconcile")feel="隣の席は、ゆっくり戻ってきた。\nKursi sebelah itu perlahan kembali.";
  else if(state.route==="routeBad")feel="雨の日、隣の席は空いたままだった。彼女は、もう来なかった。\nDi hari hujan, kursi sebelah tetap kosong. Dia nggak datang lagi.";
  else if(state.love>=5&&state.trust>=4)feel="彼女は帰り際、少しだけ長く微笑んでいた。\nDia tersenyum sedikit lebih lama dari biasanya saat pamit pulang.";
  else if(state.open>=2)feel="温かいお茶の味が、まだ残っている。\nRasa teh hangatnya masih tertinggal.";
  else if(state.trust<=1||state.love<=1)feel="彼女は少し早めに帰っていった。\nDia pulang sedikit lebih cepat dari biasanya.";
  else feel="雨上がりの空は、少しだけ明るかった。\nLangit setelah hujan terasa sedikit lebih cerah.";
  if(state.route!=="routeBad"&&ASSETS.bgms.epilog){curBgm="epilog";sceneBgm="epilog";switchBgm("epilog",true)}
  const feelParts=feel.split("\n");
  $("endFeeling").innerText=SETTINGS.lang==="jp"?feelParts[0]:(feelParts[1]||feelParts[0]);
  const et={routeRomance:["隣から、隣へ　おわり","Rute Romance selesai"],routeMama:["おかえり　おわり","Rute Mama selesai"],routeBad:["空いた席　バッドエンド","BAD END — Kursi itu kosong. Salahmu."],routeReconcile:["隣の席、もう一度　おわり","Rute Rekonsiliasi selesai"]}[state.route]||["おわり","Selesai"];
  $("endTitle").textContent=uiText(et[0],et[1]);
  $("endSub").textContent=uiText("遊んでくれてありがとう","Terima kasih sudah main");
  const hint=$("endHint");if(state.route==="routeBad"){
    document.querySelector("#endHint .hj").textContent=uiText("💡 ヒント ▾","💡 HINT ▾");
    document.getElementById("endHintBody").innerHTML=uiText(
      "押しすぎるか、冷たすぎました。恋愛には温かさと信頼を、ママには疲れを正直に伝えて甘える気持ちを大切にしてください。盾の信頼度を見てください。",
      "Kamu terlalu maksa atau terlalu dingin. Hangat dan jaga kepercayaan buat Romance; jujur soal capek dan mau dirawat buat Mama. Perhatikan meter perisai kepercayaan.");
    hint.classList.remove("hidden")}else hint.classList.add("hidden");
  $("endScreen").classList.toggle("bad",state.route==="routeBad");$("endScreen").classList.remove("hidden");
  localStorage.removeItem("vn-gahamama-auto");
}
function start(fresh){ sfx("bell"); $("cgImg").src = ASSETS.cg;
  $("fade").classList.add("on"); setTimeout(()=>$("fade").classList.remove("on"),650);
  if(fresh){const titleRainPlaying=curAmb==="hujan"&&rain&&!rain.paused;
    const titleBgmPlaying=curBgm==="rainy"&&bgm&&!bgm.paused;
    state={i:0,love:2,trust:2,open:0,force:0,showId:state.showId,started:true,playerJp:state.playerJp,playerRomaji:state.playerRomaji};backlog=[];curExpr=null;curBg=null;curAmb="hujan";curBgm="rainy";sceneBgm="rainy";pendingBgm=null;$("bgImg").src=ASSETS.bg;
    if(rain&&ASSETS.ambs.hujan){if(!titleRainPlaying)rain.src=ASSETS.ambs.hujan;rain.loop=true;rain.volume=ambVolume()}
    if(bgm&&ASSETS.bgms.rainy){if(!titleBgmPlaying)bgm.src=ASSETS.bgms.rainy;bgm.loop=true;bgm.volume=bgmTarget()}
    $("spriteWrap").classList.add("hidden")}
  if(!fresh){ /* rekonstruksi scene dari node-node sebelumnya (fix load-save bg/sprite/audio) */
    curBg=null;curAmb=null;curBgm=null;sceneBgm=null;pendingBgm=null;curExpr=null;
    $("eyecatch").classList.remove("show");$("dialog").style.visibility="";
    let bg=null,amb=null,bgmKey=null,expr=null,hide=false;
    if(loadedScene){bg=loadedScene.bg;amb=loadedScene.amb;bgmKey=loadedScene.bgm;
      expr=loadedScene.expr;hide=!!loadedScene.hide;loadedScene=null}
    for(let j=(bg&&amb&&bgmKey&&(expr||hide))?-1:state.i;j>=0;j--){const m=N[j];if(!m)continue;
      if(!bg&&m.bg)bg=m.bg;
      if(!amb&&m.amb)amb=m.amb;
      if(!bgmKey&&m.bgm)bgmKey=m.bgm;
      if(expr===null&&!hide){if(m.hideSprite)hide=true;else if(m.expr)expr=m.expr}
      if(bg&&amb&&bgmKey&&(expr||hide))break}
    if(bg&&ASSETS.bgs[bg]){curBg=bg;$("bgImg").src=ASSETS.bgs[bg]}
    if(amb&&ASSETS.ambs[amb]&&rain){curAmb=amb;rain.src=ASSETS.ambs[amb];rain.loop=true;rain.volume=ambVolume()}
    if(bgmAlt){clearInterval(bgmAlt._fade);bgmAlt.pause();bgmAlt.volume=0}
    if(bgmKey&&ASSETS.bgms[bgmKey]&&bgm){curBgm=bgmKey;sceneBgm=bgmKey;bgm.src=ASSETS.bgms[bgmKey];bgm.loop=true;bgm.volume=bgmTarget();bgm.muted=!soundOn}
    if(rain)rain.muted=!soundOn;
    if(hide||!expr)$("spriteWrap").classList.add("hidden");else setExpr(expr);
    suppressBacklog=true;
  }
  state.started=true; document.body.classList.remove("ended"); document.body.classList.add("playing"); startAudio();
  $("titleScreen").classList.add("hidden");$("endScreen").classList.add("hidden");
  $("dialog").style.display="";meters();show(state.i);
}
$("dialog").addEventListener("click",advance);
document.addEventListener("pointerdown",()=>{
  if($("eyecatch").classList.contains("show"))return;
  if(state.started){if(bgm&&bgm.paused)startAudio()}
  else playTitleAudio();
},{once:false});
document.addEventListener("click",e=>{
  if(!document.body.classList.contains("playing"))return;
  if(e.target.closest("button,#choices,#settings,#slots,#backlog,#dialog,#endScreen,#eyecatch,#nameModal"))return;
  advance();
});
document.addEventListener("keydown",e=>{
  if(!$("nameModal").classList.contains("hidden")){
    if(e.code==="Enter"){e.preventDefault();$("btnNameOk").click()}
    return;
  }
  if((e.code==="Space"||e.code==="Enter")&&!modalOpen()&&
     !(e.target&&e.target.closest&&e.target.closest("button,input,summary"))){
    e.preventDefault();advance()}});
function exitToTitle(){
  if(state.started)save("auto");
  state.started=false;clearInterval(typing); typing=null; autoOn=false; $("btnAuto").classList.remove("on"); stopSkip();stopVoice();
  $("choices").classList.remove("show");$("eyecatch").classList.remove("show");$("dialog").style.visibility="";
  document.body.classList.remove("playing");document.body.classList.remove("ended");
  pendingBgm=null;
  $("titleScreen").classList.remove("hidden"); $("endScreen").classList.add("hidden");
  playTitleAudio();
  let t=ASSETS.title;
  if(ASSETS.titles){ if(state.route==="routeRomance"&&ASSETS.titles.manja)t=ASSETS.titles.manja;
    else if(state.route==="routeMama"&&ASSETS.titles.mama)t=ASSETS.titles.mama;
    else if((state.route==="routeBad"||state.route==="routeReconcile")&&ASSETS.titles.distant)t=ASSETS.titles.distant; }
  $("cgImg").src=t||ASSETS.cg; $("cgImg").classList.add("show");
  unlockCg("title");
  if(state.route==="routeRomance")unlockCg("titleManja");
  else if(state.route==="routeMama")unlockCg("titleMama");
  else if(state.route==="routeBad"||state.route==="routeReconcile")unlockCg("titleDistant");
  $("btnContinue").style.display=localStorage.getItem("vn-gahamama-auto")?"":"none";
  toast("タイトルに戻った · Kembali ke judul, progres tersimpan");
}
$("btnExit").onclick=e=>{e.stopPropagation();exitToTitle()};
$("btnGallery").onclick=()=>openGallery();
$("btnGalClose").onclick=()=>$("gallery").classList.add("hidden");
$("btnGalCardLang").onclick=e=>{e.stopPropagation();toggleCardLang()};
$("btnSlotCardLang").onclick=e=>{e.stopPropagation();toggleCardLang()};
$("galView").onclick=()=>$("galView").classList.add("hidden");
function syncNameOk(){
  const ok=!!$("inNameRomaji").value.trim();
  $("btnNameOk").setAttribute("aria-disabled",ok?"false":"true");
  if(ok)$("nameError").classList.remove("show");
  return ok;
}
function confirmName(romaji,jp){
  state.playerRomaji=romaji;state.playerJp=jp;
  localStorage.setItem("vn-gahamama-playerRomaji",state.playerRomaji);
  localStorage.setItem("vn-gahamama-playerJp",state.playerJp);
  $("nameModal").classList.add("hidden");start(true);
}
$("btnStart").onclick=()=>{
  $("inNameRomaji").value=localStorage.getItem("vn-gahamama-playerRomaji")||"";
  $("inNameJp").value=localStorage.getItem("vn-gahamama-playerJp")||"";
  $("nameError").classList.remove("show");syncNameOk();
  $("nameModal").classList.remove("hidden");setTimeout(()=>$("inNameRomaji").focus(),80)};
$("inNameRomaji").addEventListener("input",syncNameOk);
$("btnNameClose").onclick=()=>$("nameModal").classList.add("hidden");
$("btnNameOk").onclick=()=>{
  if(!syncNameOk()){$("nameError").classList.add("show");
    toast("名前を入れてね · Isi nama panggilan dulu ya",2600);
    $("inNameRomaji").focus();return}
  const romaji=$("inNameRomaji").value.trim();
  confirmName(romaji,$("inNameJp").value.trim()||romaji)};
$("btnNameDefault").onclick=()=>confirmName("Hikigaya","比企谷");
$("btnAgain").onclick=()=>start(true);
$("btnContinue").onclick=()=>{if(load("auto"))start(false)};
/* ---- save slots dengan thumbnail ---- */
let slotsMode="save", slotsPage=1;
const SLOT_TOTAL=30, SLOT_PER_PAGE=6, SLOT_PAGES=Math.ceil(SLOT_TOTAL/SLOT_PER_PAGE);
function slotData(k){try{return JSON.parse(localStorage.getItem("vn-gahamama-slot"+k))}catch(e){return null}}
function renderSlotPager(){
  $("btnSlotPrev").disabled=slotsPage<=1;
  $("btnSlotNext").disabled=slotsPage>=SLOT_PAGES;
  $("slotPageLabel").textContent=uiText("ページ ","Halaman ")+slotsPage+" / "+SLOT_PAGES;
  const nums=$("slotPageNums");nums.innerHTML="";
  for(let pg=1;pg<=SLOT_PAGES;pg++){
    const nb=document.createElement("button");nb.textContent=pg;
    nb.className=pg===slotsPage?"on":"";
    nb.setAttribute("aria-label",uiText("ページ ","Halaman ")+pg);
    if(pg===slotsPage)nb.setAttribute("aria-current","page");
    nb.onclick=()=>openSlots(slotsMode,pg);
    nums.appendChild(nb);
  }
}
function openSlots(mode,page){ slotsMode=mode;
  if(page)slotsPage=Math.max(1,Math.min(SLOT_PAGES,page));
  $("slotsTitle").textContent=mode==="save"?uiText("セーブ","Simpan"):uiText("ロード","Muat");
  $("slotsHint").textContent=mode==="save"
    ?uiText("保存するスロットを選んでください。","Pilih slot untuk menyimpan.")
    :uiText("読み込むスロットを選んでください。","Pilih slot untuk memuat.");
  const grid=$("slotGrid");grid.innerHTML="";
  const slotFrom=(slotsPage-1)*SLOT_PER_PAGE+1, slotTo=Math.min(SLOT_TOTAL,slotsPage*SLOT_PER_PAGE);
  for(let k=slotFrom;k<=slotTo;k++){
    let d=slotData(k);if(d&&!validState(d.state))d=null;
    const b=document.createElement("button");b.className="slot";
    let thumb,meta;
    if(d&&d.thumb){
      thumb=`<img class="bg" src="${d.thumb.cg?(ASSETS.cgs[d.thumb.cgKey]||ASSETS.cg):(ASSETS.bgs[d.thumb.bgKey]||ASSETS.bg)}">`+
        (d.thumb.expr&&!d.thumb.cg?`<img class="sp" src="${ASSETS.sprites[d.thumb.expr]||""}">`:"");
      const dateText=d.thumb.ts?new Date(d.thumb.ts).toLocaleString(cardText("ja-JP","id-ID"),
        {day:"numeric",month:"short",hour:"2-digit",minute:"2-digit"}):(d.thumb.date||"");
      meta=`<div class="prev"></div><div class="sub2">${escHtml(dateText)} · ❤ ${d.state.love} · 🤝 ${d.state.trust}</div>`;
    }else{ thumb=`<div class="empty">— ${cardText("空き","Kosong")} —</div>`;
      meta=`<div class="prev" style="color:#a06a55">${cardText("データなし","Tidak ada data")}</div>`; }
    const routeKey=(d&&d.meta&&d.meta.route)||(d&&d.state&&d.state.route);
    const routeName=cardText(
      {routeRomance:"恋愛",routeMama:"ママ",routeBad:"バッドエンド",routeReconcile:"和解"}[routeKey]||"",
      {routeRomance:"Romance",routeMama:"Mama",routeBad:"Bad End",routeReconcile:"Rekonsiliasi"}[routeKey]||"");
    const chapName=d&&d.meta?cardText(d.meta.chapter||"",d.meta.chapterId||d.meta.chapter||""):"";
    const slotLabel=d?(routeName&&chapName?routeName+" · "+chapName:
      (chapName||routeName||cardText("第一章「雨宿り」","Chapter 1 “Berteduh dari Hujan”"))):cardText("空き","Kosong");
    b.innerHTML=`<div class="thumb">${thumb}</div><div class="meta"><div class="no">${cardText("スロット","SLOT")} ${k} · ${escHtml(slotLabel)}</div>${meta}</div>`;
    if(d&&d.thumb){const last=[...(d.backlog||[])].reverse().find(r=>r&&r.jp);
      b.querySelector(".prev").textContent=cardLangNow()==="jp"?(d.thumb.preview||""):
        (last?(last.id||""):(d.thumb.previewId||""));}
    b.onclick=()=>{
      if(slotsMode==="save"){
        if(!state.started){toast("先にゲームを始めてください · Mulai permainan dulu ya");return}
        const n=N[state.i]||{};
        const data={state,backlog,meta:saveMeta(),thumb:{cg:!!n.cg,cgKey:n.cg===true?"cg01":n.cg,bgKey:curBg,expr:curExpr,
          preview:n.choice?"選択肢…":(n.name?n.name+"：":"")+(pname(n.jp||"")),previewId:n.choice?"Pilihan…":(n.name?n.name+"：":"")+(pname(n.id||"")),ts:Date.now(),
          date:new Date().toLocaleString("id-ID",{day:"numeric",month:"short",hour:"2-digit",minute:"2-digit"})}};
        try{localStorage.setItem("vn-gahamama-slot"+k,JSON.stringify(data))}catch(e){toast("保存できない · Penyimpanan penuh, gagal menyimpan");return}
        sfx("chime");toast("スロット"+k+"に保存しました · Tersimpan di Slot "+k+" 💾");openSlots("save");
      }else{
        if(!d||!validState(d.state)){toast("空きスロット／データ破損 · Slot kosong / data rusak");return}
        if(!load("slot"+k)){toast("空きスロット／データ破損 · Slot kosong / data rusak");return}
        curExpr=null;
        $("slots").classList.remove("show");start(false);toast("スロット"+k+"から読み込みました · Dimuat dari Slot "+k+" 📂");
      }
    };
    grid.appendChild(b);
  }
  renderSlotPager();
  $("slots").classList.add("show");
}
$("btnSlotPrev").onclick=()=>{if(slotsPage>1)openSlots(slotsMode,slotsPage-1)};
$("btnSlotNext").onclick=()=>{if(slotsPage<SLOT_PAGES)openSlots(slotsMode,slotsPage+1)};
$("btnSave").onclick=e=>{e.stopPropagation();openSlots("save")};
$("btnLoad").onclick=e=>{e.stopPropagation();openSlots("load")};
$("btnTitleLoad").onclick=()=>openSlots("load");
function openSettings(){applySettings();$("settings").style.display="block"}
$("btnTitleSettings").onclick=openSettings;
$("btnSettings").onclick=e=>{e.stopPropagation();openSettings()};
$("btnSettingsClose").onclick=()=>$("settings").style.display="none";
["textSpeed","autoDelay","bgmVol","ambVol","voiceVol","dialogOpacity"].forEach(k=>{
  $("set-"+k).oninput=e=>{SETTINGS[k]=+e.target.value;applySettings();
    if(k==="bgmVol"||k==="ambVol"){if(state.started)startAudio();else playTitleAudio()}};});
$("setFuriOn").onclick=()=>{SETTINGS.furigana=1;applySettings();rerenderActive()};
$("setFuriOff").onclick=()=>{SETTINGS.furigana=0;applySettings();rerenderActive()};
$("setHapticOn").onclick=()=>{SETTINGS.haptic=1;applySettings();haptic([18,40,18])};
$("setHapticOff").onclick=()=>{SETTINGS.haptic=0;applySettings()};
$("setIdOn").onclick=()=>{state.showId=true;SETTINGS.showId=1;$("id").classList.remove("hidden");applySettings();rerenderActive()};
$("setIdOff").onclick=()=>{state.showId=false;SETTINGS.showId=0;$("id").classList.add("hidden");applySettings();rerenderActive()};
$("setLangJp").onclick=()=>{SETTINGS.lang="jp";applySettings();rerenderActive()};
$("setLangId").onclick=()=>{SETTINGS.lang="id";applySettings();rerenderActive()};
/* ---- galeri musik ---- */
const MUSIC=[["rainy","雨のカフェ","Kafe Hujan"],["cerah","晴れた午後のカフェ","Kafe Cerah Sore"],
 ["apartemen","夕ごはん","Makan Malam di Apartemen"],["pengakuan","隣から、隣へ","Pengakuan"],
 ["dirawat","お粥と毛布","Dirawat Malam Hari"],["pantai","夏の海","Pantai Musim Panas"],
 ["epilog","あなたの席","Epilog — Kursimu"],["badend","空いた席","Bad End — Kursi Kosong"],["akuarium","青いトンネル","Date Akuarium — Terowongan Biru"],["ciuman","初めてのちゅっ","Ciuman Pertama"],["lamaran","隣の席で","Lamaran Kafe — First Ray of Hope"]];
function openMusic(){const list=$("musicList");list.innerHTML="";
  MUSIC.forEach(([key,jp,id])=>{const b=document.createElement("button");
    const playing=curBgm===key&&bgm&&!bgm.paused;
    b.className="musItem"+(playing?" playing":"");
    b.innerHTML=`<span class="mplay">${playing?"■":"▶"}</span><span><span class="mjp2"></span><div class="mid2"></div></span>`;
    b.querySelector(".mjp2").textContent=uiText(jp,id);b.querySelector(".mid2").style.display="none";
    b.onclick=()=>{if(!bgm||!ASSETS.bgms[key])return;
      if(curBgm===key&&!bgm.paused){bgm.pause()}
      else{curBgm=key;soundOn=true;$("btnSound").textContent="🔊";switchBgm(key,true)}
      setTimeout(openMusic,60)};
    list.appendChild(b)});
  $("music").classList.remove("hidden")}
function closeMusic(){$("music").classList.add("hidden");
  if(!state.started){playTitleAudio();return}
  const want=sceneBgm;
  if(want&&ASSETS.bgms[want]){if(curBgm!==want){curBgm=want;switchBgm(want,true)}
    else if(soundOn&&bgm&&bgm.paused)bgm.play().catch(()=>{})}}
$("btnMusicClose").onclick=closeMusic;
$("btnOpenMusic").onclick=()=>{$("settings").style.display="none";openMusic()};
/* ---- export / import save ---- */
$("btnExportSave").onclick=()=>{
  const data={};for(let i=0;i<localStorage.length;i++){const k=localStorage.key(i);
    if(k&&k.startsWith("vn-gahamama-"))data[k]=localStorage.getItem(k)}
  const blob=new Blob([JSON.stringify({app:"amayadori-no-tonari",version:1,
    exportedAt:new Date().toISOString(),data},null,2)],{type:"application/json"});
  const a=document.createElement("a");a.href=URL.createObjectURL(blob);
  a.download="amayadori-save-"+new Date().toISOString().slice(0,10)+".json";
  document.body.appendChild(a);a.click();a.remove();
  setTimeout(()=>URL.revokeObjectURL(a.href),4000);
  toast("セーブを書き出した · Save diexport 💾")};
$("btnImportSave").onclick=()=>$("importFile").click();
$("importFile").onchange=e=>{const f=e.target.files[0];e.target.value="";if(!f)return;
  f.text().then(t=>{let d;try{d=JSON.parse(t)}catch(err){toast("ファイルが違う · File tidak valid");return}
    const data=(d&&d.data&&typeof d.data==="object")?d.data:d;
    const keys=Object.keys(data||{}).filter(k=>k.startsWith("vn-gahamama-"));
    if(!keys.length){toast("セーブが見つからない · Save tidak ditemukan");return}
    if(!confirm(uiText("このセーブを読み込みますか？現在のデータは上書きされます（"+keys.length+"件）。","Import save ini? Data sekarang akan ditimpa ("+keys.length+" item).")))return;
    if(keys.some(k=>typeof data[k]!=="string")){toast("ファイルが違う · File tidak valid");return}
    try{keys.forEach(k=>localStorage.setItem(k,data[k]))}catch(e){toast("保存できない · Penyimpanan penuh");return}
    toast("読み込んだ · Save diimport, memuat ulang…");
    setTimeout(()=>location.reload(),700);
  }).catch(()=>toast("読み込めない · Gagal membaca file"))};
/* ---- skip teks terbaca ---- */
$("btnSkip").onclick=e=>{e.stopPropagation();
  if(skipOn){stopSkip();return}
  if(!state.started)return;
  if($("choices").classList.contains("show")){toast("選択肢 · Pilih dulu ya");return}
  autoOn=false;$("btnAuto").classList.remove("on");clearTimeout(autoTimer);
  skipOn=true;$("btnSkip").classList.add("on");toast("既読スキップ ▶ · Skip ▶ teks terbaca");
  eyeToken++;$("eyecatch").classList.remove("show");$("dialog").style.visibility="";if(pendingBgm){const pb=pendingBgm;pendingBgm=null;curBgm=pb;switchBgm(pb,false,true)}
  if(typing){clearInterval(typing);typing=null;const n=N[state.i];
    $("jp").innerHTML=furiTokens(pname(n.jp)).map(t=>t.h).join("");$("id").textContent=state.showId?pname(n.id):"";
    $("spriteWrap").classList.remove("talking")}
  skipTimer=setTimeout(runSkip,60)};
applySettings();
$("btnSound").textContent=soundOn?"🔊":"🔇";
$("btnId").classList.toggle("off",!state.showId);
$("id").classList.toggle("hidden",!state.showId);
playTitleAudio();
$("btnSlotsClose").onclick=()=>$("slots").classList.remove("show");
$("btnAuto").onclick=e=>{e.stopPropagation();autoOn=!autoOn;
  $("btnAuto").classList.toggle("on",autoOn);toast(autoOn?uiText("オート ▶","Auto ▶"):uiText("オート停止","Auto berhenti"));scheduleAuto()};
$("btnSound").onclick=e=>{e.stopPropagation();soundOn=!soundOn;SETTINGS.soundOn=soundOn?1:0;applySettings();
  $("btnSound").textContent=soundOn?"🔊":"🔇";
  if(soundOn){if(state.started)startAudio();else playTitleAudio()}
  else{[rain,bgm,bgmAlt].forEach(a=>{if(a)a.pause()});stopVoice()}};
$("btnFull").onclick=e=>{e.stopPropagation();
  if(document.fullscreenElement)document.exitFullscreen();
  else if(document.documentElement.requestFullscreen)document.documentElement.requestFullscreen().catch(()=>{});
  else toast("すでに全画面です · Sudah fullscreen")};
if(!document.fullscreenEnabled&&!document.documentElement.requestFullscreen)$("btnFull").style.display="none";
$("btnId").onclick=e=>{e.stopPropagation();state.showId=!state.showId;SETTINGS.showId=state.showId?1:0;
  $("btnId").classList.toggle("off",!state.showId);
  $("id").classList.toggle("hidden",!state.showId);applySettings();rerenderActive()};
$("btnBacklog").onclick=e=>{e.stopPropagation();const b=$("backlog");
  b.innerHTML=backlog.map(r=>`<div class="row"><div class="bn"></div><div class="bj"></div><div class="bi"></div></div>`).join("");
  [...b.children].forEach((el,i)=>{el.querySelector(".bn").textContent=backlog[i].name;
    el.querySelector(".bj").innerHTML=furiTokens(backlog[i].jp).map(t=>t.h).join("");
    el.querySelector(".bi").textContent=state.showId?backlog[i].id:""});
  b.classList.add("show");b.scrollTop=b.scrollHeight};
$("backlog").onclick=()=>$("backlog").classList.remove("show");
if(localStorage.getItem("vn-gahamama-auto"))$("btnContinue").style.display="";
meters();
if(location.hash==="#demo"){start(true);show(N.findIndex(n=>n.name&&n.expr==="melambai"))} /* pratinjau gameplay */
if(location.hash==="#settings")openSettings();
if(location.hash==="#choice"){start(true);show(N.findIndex(n=>n.choice))}
if(location.hash==="#romance"){start(true);show(byLabel.routeRomance)}
if(location.hash==="#mama"){start(true);show(byLabel.routeMama)}
if(location.hash==="#bad"){start(true);show(byLabel.routeBad)}
</script>
<div id="exitModal" class="hidden" style="position:absolute;inset:0;z-index:50;background:rgba(10,8,7,.78);display:flex;align-items:center;justify-content:center">
  <div class="nameCard"><div class="nameJp">終わりますか？</div><div class="nameId">Keluar dari game?</div>
  <div class="nameHint" id="exitHint">Progres tersimpan otomatis. Besok juga hujan, kursi sebelah menunggumu.</div>
  <button class="ghostbtn" id="btnExitStay" style="margin:0 6px">Stay</button>
  <button class="bigbtn" id="btnExitYes" style="margin:0 6px;padding:10px 26px">Exit</button></div></div>
<script>
(function(){
  var modal=document.getElementById("exitModal"); modal.classList.add("hidden"); modal.style.display="none";
  function showExit(){modal.style.display="flex"}
  function hideExit(){modal.style.display="none"}
  document.getElementById("btnExitStay").onclick=function(){hideExit();history.pushState(null,"",location.href)};
  document.getElementById("btnExitYes").onclick=function(){
    hideExit();
    if(document.body.classList.contains("playing"))exitToTitle();
    if(window.AndroidBridge&&AndroidBridge.exitApp)AndroidBridge.exitApp();
  };
  window.__vnBack=function(){
    var slots=document.getElementById("slots"),settings=document.getElementById("settings"),
        backlog=document.getElementById("backlog"),gallery=document.getElementById("gallery"),
        galView=document.getElementById("galView"),nameModal=document.getElementById("nameModal");
    if(modal.style.display==="flex"){hideExit();return true}
    if(galView&&!galView.classList.contains("hidden")){galView.classList.add("hidden");return true}
    if(gallery&&!gallery.classList.contains("hidden")){gallery.classList.add("hidden");return true}
    var music=document.getElementById("music");
    if(music&&!music.classList.contains("hidden")){closeMusic();return true}
    if(slots&&slots.classList.contains("show")){slots.classList.remove("show");return true}
    if(settings&&settings.style.display==="block"){settings.style.display="none";return true}
    if(backlog&&backlog.classList.contains("show")){backlog.classList.remove("show");return true}
    if(nameModal&&!nameModal.classList.contains("hidden")){nameModal.classList.add("hidden");return true}
    if(document.body.classList.contains("playing")){exitToTitle();return true}
    showExit();return true;
  };
  history.pushState(null,"",location.href);
  window.addEventListener("popstate",function(){window.__vnBack();history.pushState(null,"",location.href)});
})();
</script>
</body>
</html>
"""

def font_css():
    """Subset font Jepang ke karakter yang dipakai, tanam sebagai woff2 base64."""
    from fontTools import subset
    chars = set(HTML) | set(chr(c) for c in range(0x20, 0x7F))
    chars |= set(chr(c) for c in range(0x3000, 0x30FF))  # kana + tanda baca JP
    text = "".join(sorted(chars))
    css = ""
    for family, fname in [("Zen Maru Gothic", "ZenMaruGothic-Bold.ttf"),
                          ("M PLUS Rounded 1c", "MPLUSRounded1c-Medium.ttf"),
                          ("Shippori Mincho", "ShipporiMincho-Bold.ttf"),
                          ("Kiwi Maru", "KiwiMaru-Regular.ttf")]:
        text = "".join(sorted(chars))
        path = os.path.join(ASSETS, "fonts", fname)
        if not os.path.exists(path):
            continue
        font = subset.load_font(path, subset.Options(flavor="woff2"))
        ss = subset.Subsetter(options=subset.Options(flavor="woff2", layout_features="*"))
        ss.populate(text=text)
        ss.subset(font)
        buf = io.BytesIO()
        font.save(buf)
        b64 = base64.b64encode(buf.getvalue()).decode()
        css += (f"@font-face{{font-family:'{family}';src:url(data:font/woff2;base64,{b64}) "
                f"format('woff2');font-weight:700;font-display:swap}}\n")
        print("font", family, len(buf.getvalue()))
    return css

out = HTML.replace("__ASSETS__", assets_js).replace("/*__FONTS__*/", font_css())
out_path = os.path.join(BASE, "VN-Gahamama-Demo-Chapter1.html")
with open(out_path, "w", encoding="utf-8") as f:
    f.write(out)
print(out_path, os.path.getsize(out_path), "sprites", len(sprites), "bg", bg_path, "cg", cg_path)
