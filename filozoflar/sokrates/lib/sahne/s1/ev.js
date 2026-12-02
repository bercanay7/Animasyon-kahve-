// EV seti, SAHİP-1: P025. Bu dosyayı yalnız bu sahip değiştirir.
// Kurallar: lib/sahne/KILAVUZ.md. Yer tutucu: yt(id) + ytYazi(id); gerçek çizim gelince yerine planın kendi draw/over'ı konur.
// Genel adlar set önekiyle başlar (ör. s1ev_…); başka dosyanın adıyla çakışmasın.
'use strict';
(() => {
  // P025 · geniş · C06@Evde · Ev: Ksanthippe ve üç oğul (biri neredeyse yetişkin, ikisi çocuk); kapı aralık
  //   C06@getirmedi: kesme: mahkemede Sokrates yalnız
  plan('P025', yt('P025'), { over: ytYazi('P025') });
})();
