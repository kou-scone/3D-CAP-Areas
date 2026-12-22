# 3D CAP Areas v0.7.0

World of WarshipsのCAP境界を、実際の3D戦闘画面に円で表示するMODです。
観戦や実況でエリアの位置を把握しやすくします。大きな文字や塗りつぶしは追加しません。

## 表示

- 未占領：白
- 標準HUDの味方側が所有：緑
- 標準HUDの敵側が所有：赤
- 両チームがエリア内にいる踏み合い：黄色（所有色より優先）

片側だけが相手のCAPを踏んでいる場合は、所有状態に応じた色を保ちます。
緑・赤はゲームのrelationに従います。観戦対象を変えてもAlpha/Bravoの色を
絶対固定する仕様は保証していません。
船や島の陰では線が隠れます。砲弾や軌跡との重なり順は完全には解決していません。

## 対応・依存

動作確認：WoWS 15.9.0、build 13357625。複数のリプレイで目視確認済み。
全マップ・全ルール・将来のバージョンを網羅した検証は行っていません。
TTaroのMODやAslainは不要です。ゲーム標準のModsAPIとSpatialUIを使います。
他のMODを全て外した環境での起動確認は未実施です。
3D CAP AreasはWargamingのMOD審査で承認されました。

## 導入

1. ゲームを完全に終了します。
2. 実際に起動するバージョンのフォルダーを開きます。
   今回の確認環境では World of Warships/bin/13357625/ です。
   更新後や古いリプレイでは、使用するbuildフォルダーが異なる場合があります。
3. ZIP内の res_mods フォルダーを、そのbuildフォルダーへコピーします。
   既存のres_modsと結合し、res_mods全体を置き換えないでください。
   PnFModsLoader.pyが既にある場合は、既存ファイルをそのまま使えます。
4. 次の配置になっていることを確認してゲームを起動します。

    bin/<使用するbuild>/res_mods/PnFModsLoader.py
    bin/<使用するbuild>/res_mods/PnFMods/ThreeDCapAreas/Main.py

## 設定

Main.pyの冒頭をテキストエディターで編集します。

    LINE_WIDTH = 3
    OPACITY = 0.3
    SEA_HEIGHT = 0

LINE_WIDTHは線幅、OPACITYは不透明度（0.0～1.0）です。
初期設定はLDR描画、線幅3、不透明度50%、海面高さ0です。
踏み合いの黄色は #FFCC33（TTaro Minimapと同じ色）です。
保存後はゲームを完全に終了して起動し直してください。設定画面やキー操作はありません。

## 削除・不具合確認

ゲームを終了し、自分で配置した PnFMods/ThreeDCapAreas フォルダーを削除します。
他のMODが使用する可能性があるため、共通のPnFModsLoader.pyは残してください。

表示されない場合は配置先のbuildと、profile/python.logの [ThreeDCapAreas] を確認します。
問い合わせ時はゲームバージョン、マップ・ルール、状況、関連するログ行を添えてください。

## 謝辞

開発にあたり、TTaro氏の3D Radar・3D Hydro・Minimapを参考にしました。
これらのMODの開発と公開に感謝します。

- 3D Radar: https://github.com/AndrewTaro/ThreeDimentionalRadar
- 3D Hydro: https://github.com/AndrewTaro/ThreeDimentionalHydro
- Minimap: https://github.com/AndrewTaro/TTaroMinimap

公式MODポリシー：
https://www.wargaming.net/support/en/products/wows/article/10720/
