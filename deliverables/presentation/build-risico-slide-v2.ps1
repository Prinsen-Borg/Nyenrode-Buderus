# Builds v2-risico-slide.pptx: one slide with a risk matrix (likelihood x impact) and the
# mitigations, each anchored in the programme or the architecture (task from the group
# meeting of 23 Nov 2026). Runs PowerPoint through COM, so Windows with Office is needed.
param([string]$Out = "$PSScriptRoot\v2-risico-slide.pptx", [string]$Png = "$PSScriptRoot\v2-risico-slide.png")
$ErrorActionPreference = 'Stop'

# design/tokens.css values; COM wants BGR integers
function C($hex) { [Convert]::ToInt32($hex.Substring(0,2),16) + 256*[Convert]::ToInt32($hex.Substring(2,2),16) + 65536*[Convert]::ToInt32($hex.Substring(4,2),16) }
$INK=C '18242F'; $BODY=C '3D4B57'; $MUTED=C '6B7A86'; $LINE=C 'DDE3E8'; $WHITE=C 'FFFFFF'
$NAVY=C '1F3A5F'; $NAVY2=C '2D5487'; $TINT=C 'E9EFF6'
$GREEN=C 'E6F3EB'; $AMBER=C 'FBF1E3'; $RED=C 'F6E3E3'
$FONT='Segoe UI'; $FONTB='Segoe UI Semibold'

function TB($s, $l, $t, $w, $h, $text, $size, $color, $font=$FONT, $align=1) {
  $b = $s.Shapes.AddTextbox(1, [single]$l, [single]$t, [single]$w, [single]$h)
  $tf = $b.TextFrame; $tf.WordWrap = -1; $tf.AutoSize = 0
  $tf.MarginLeft = 0; $tf.MarginRight = 0; $tf.MarginTop = 0; $tf.MarginBottom = 0
  $r = $tf.TextRange; $r.Text = $text; $r.Font.Name = $font; $r.Font.Size = [single]$size; $r.Font.Color.RGB = $color
  $r.ParagraphFormat.Alignment = [int]$align; return $b }

function RECT($s, $l, $t, $w, $h, $fill, $line=$null, $type=1) {
  $b = $s.Shapes.AddShape($type, [single]$l, [single]$t, [single]$w, [single]$h)
  if ($null -eq $fill) { $b.Fill.Visible = 0 } else { $b.Fill.Visible = -1; $b.Fill.Solid(); $b.Fill.ForeColor.RGB = $fill }
  if ($null -eq $line) { $b.Line.Visible = 0 } else { $b.Line.Visible = -1; $b.Line.ForeColor.RGB = $line; $b.Line.Weight = [single]0.75 }
  $b.Shadow.Visible = 0; return $b }

function LABEL($b, $text, $size, $color, $font=$FONTB) {
  $tf = $b.TextFrame; $tf.MarginLeft = 0; $tf.MarginRight = 0; $tf.MarginTop = 0; $tf.MarginBottom = 0; $tf.VerticalAnchor = 3
  $r = $tf.TextRange; $r.Text = $text; $r.Font.Name = $font; $r.Font.Size = [single]$size; $r.Font.Color.RGB = $color; $r.ParagraphFormat.Alignment = 2 }

# ---- Risks: likelihood and impact on a 1-3 scale are the group's assessment (assumption) ----
$risks = @(
  @{ n='2'; k=2; i=3; risk='Productiestilstand door koppeling of wijziging op een lijn';
     mit='Besturing (PLC/SCADA) blijft lokaal; edge buffert; getest terugvalplan; plantmanager heeft go/no-go';
     where='Architectuur + poort G2'; cobit='DSS01, DSS04' },
  @{ n='1'; k=3; i=3; risk='Cyberaanval via de OT/IT-grens (vlak netwerk, OEM-tunnels, Windows XP)';
     mit='OT-DMZ per fabriek met zones en conduits (IEC 62443); één beheerd remote-access-punt; XP-systemen isoleren';
     where='Architectuur'; cobit='APO13, DSS05' },
  @{ n='4'; k=3; i=2; risk='Legacy-lijnen niet (veilig) te koppelen: vertraging en minder baten';
     mit='Legacy in golf 3; eerst isoleren, retrofit alleen met eigen business case; buffer per golf';
     where='Programma (golven)'; cobit='BAI02, BAI06' },
  @{ n='6'; k=2; i=2; risk='Onbetrouwbare data of AI-advies (fout-positieven): operators haken af';
     mit='AI adviseert, mens beslist; datakwaliteit en modelmonitoring; juistheid meldingen meten in golf 1';
     where='Platform + poort G3'; cobit='APO14, DSS06' },
  @{ n='3'; k=2; i=3; risk='Baten niet aantoonbaar of extra output niet verkoopbaar';
     mit='Volgende golf pas na waardebewijs; Finance valideert de meting; gevoeligheid: 3,4 jaar terugverdientijd';
     where='Programma (G1, G3)'; cobit='EDM02, APO05' },
  @{ n='7'; k=2; i=2; risk='Afhankelijk van één platformleverancier';
     mit='Exit-, data-export- en supporteisen vóór de platformkeuze; open standaarden (OPC UA, MQTT)';
     where='Architectuur'; cobit='APO10, APO12' },
  @{ n='5'; k=3; i=2; risk='Te weinig OT/IT- en data-skills; geen adoptie op de vloer';
     mit='Digital champion per fabriek; leerpad; operators in productteams en in de PI-planning';
     where='Programma (SAFe ART)'; cobit='APO07, BAI05' })

$pp = New-Object -ComObject PowerPoint.Application
$pres = $pp.Presentations.Add(0)
$pres.PageSetup.SlideWidth = [single]960; $pres.PageSetup.SlideHeight = [single]540
$s = $pres.Slides.AddSlide(1, $pres.SlideMaster.CustomLayouts.Item(7))
$s.FollowMasterBackground = 0; $s.Background.Fill.Solid(); $s.Background.Fill.ForeColor.RGB = $WHITE

TB $s 48 18 600 14 "RISICO'S EN MITIGERENDE MAATREGELEN" 10 $NAVY2 $FONTB | Out-Null
TB $s 48 36 864 40 "Zeven risico's, elk geborgd in het programma of de architectuur" 24 $INK $FONTB | Out-Null

# ---- Risk matrix: columns = likelihood, rows = impact ----
$x0 = 84; $y0 = 112; $cw = 78; $ch = 74
TB $s 48 92 270 14 'Kans × impact (inschatting groep)' 10 $NAVY2 $FONTB | Out-Null
for ($row = 0; $row -lt 3; $row++) { for ($col = 0; $col -lt 3; $col++) {
  $imp = 3 - $row; $kan = $col + 1; $score = $imp + $kan
  $fill = if ($score -ge 5) { $RED } elseif ($score -eq 4) { $AMBER } else { $GREEN }
  RECT $s ($x0 + $col*$cw) ($y0 + $row*$ch) $cw $ch $fill $WHITE | Out-Null } }
$lv = @('Hoog','Middel','Laag')
for ($row = 0; $row -lt 3; $row++) { TB $s 46 ($y0 + $row*$ch + $ch/2 - 6) 34 12 $lv[$row] 8.5 $MUTED $FONT 3 | Out-Null }
$lh = @('Laag','Middel','Hoog')
for ($col = 0; $col -lt 3; $col++) { TB $s ($x0 + $col*$cw) ($y0 + 3*$ch + 4) $cw 12 $lh[$col] 8.5 $MUTED $FONT 2 | Out-Null }
TB $s $x0 ($y0 + 3*$ch + 18) (3*$cw) 12 'Kans →' 9 $BODY $FONTB 2 | Out-Null
$t = TB $s 6 ($y0 + 1.5*$ch - 6) 60 12 'Impact →' 9 $BODY $FONTB 2; $t.Rotation = 270; $t.Left = [single]4; $t.Top = [single]($y0 + 1.5*$ch - 6)

# Bubbles: spread risks that share a cell
$cells = @{}
foreach ($r in $risks) { $key = "$($r.k)-$($r.i)"; if (-not $cells.ContainsKey($key)) { $cells[$key] = @() }; $cells[$key] += $r }
foreach ($key in $cells.Keys) {
  $list = $cells[$key]; $cnt = $list.Count
  for ($j = 0; $j -lt $cnt; $j++) {
    $r = $list[$j]; $col = $r.k - 1; $row = 3 - $r.i
    $cx = $x0 + $col*$cw + $cw/2 + ($j - ($cnt-1)/2) * 30; $cy = $y0 + $row*$ch + $ch/2
    $o = RECT $s ($cx - 13) ($cy - 13) 26 26 $NAVY $null 9
    LABEL $o $r.n 11 $WHITE } }

$lg = @(@($RED,'Eerst aanpakken'),@($AMBER,'Actief bewaken'),@($GREEN,'Accepteren'))
for ($j = 0; $j -lt 3; $j++) { $ly = $y0 + 3*$ch + 40 + $j*16
  RECT $s $x0 $ly 12 12 $lg[$j][0] $LINE | Out-Null
  TB $s ($x0 + 18) ($ly - 1) 200 12 $lg[$j][1] 9 $BODY | Out-Null }

# ---- Mitigation table ----
$tx = 336; $tw = 576
$rows = @(,@('#','Risico','Mitigatie','Geborgd in','COBIT 2019'))
foreach ($r in ($risks | Sort-Object { [int]$_.n })) { $rows += ,@($r.n, $r.risk, $r.mit, $r.where, $r.cobit) }
$sh = $s.Shapes.AddTable($rows.Count, 5, [single]$tx, [single]92, [single]$tw, [single](20*$rows.Count))
$tbl = $sh.Table; $tbl.ApplyStyle('{2D5ABB26-0587-4C30-8999-92F81FD0307C}', $false)
$widths = @(20, 150, 252, 88, 66)
for ($c = 1; $c -le 5; $c++) { $tbl.Columns.Item($c).Width = [single]$widths[$c-1] }
for ($ri = 1; $ri -le $rows.Count; $ri++) { for ($c = 1; $c -le 5; $c++) {
  $cell = $tbl.Cell($ri, $c); $cs = $cell.Shape; $tf = $cs.TextFrame
  $tf.MarginLeft = [single]4; $tf.MarginRight = [single]4; $tf.MarginTop = [single]4; $tf.MarginBottom = [single]4; $tf.VerticalAnchor = 1
  $tr = $tf.TextRange; $tr.Text = [string]$rows[$ri-1][$c-1]; $tr.Font.Name = $FONT; $tr.Font.Size = [single]10; $tr.Font.Color.RGB = $BODY
  if ($ri -eq 1) { $cs.Fill.Visible = -1; $cs.Fill.Solid(); $cs.Fill.ForeColor.RGB = $NAVY; $tr.Font.Color.RGB = $WHITE; $tr.Font.Name = $FONTB }
  else { $cs.Fill.Visible = 0
    if ($c -eq 1) { $tr.Font.Name = $FONTB; $tr.Font.Color.RGB = $NAVY; $tr.ParagraphFormat.Alignment = 2 }
    if ($c -eq 2) { $tr.Font.Name = $FONTB; $tr.Font.Color.RGB = $INK }
    if ($c -eq 4) { $tr.Font.Color.RGB = $NAVY2; $tr.Font.Name = $FONTB } }
  $bd = $cell.Borders.Item(3); $bd.Visible = -1; $bd.ForeColor.RGB = $LINE; $bd.Weight = [single]0.75 } }
for ($ri = 1; $ri -le $rows.Count; $ri++) { $tbl.Rows.Item($ri).Height = [single]10 }

# ---- Key message and footnote ----
$k = RECT $s 48 436 864 48 $NAVY $null 5; $k.Adjustments.Item(1) = [single]0.12
$tf = $k.TextFrame; $tf.MarginLeft = [single]14; $tf.MarginRight = [single]14; $tf.VerticalAnchor = 3
$r = $tf.TextRange; $r.Text = 'De grootste risico''s zitten op de OT/IT-grens en bij legacy-lijnen. Daarom: eerst segmenteren, legacy als laatste, en elke golf pas vrijgeven na bewijs van waarde én veilige werking.'
$r.Font.Name = $FONT; $r.Font.Size = [single]11.5; $r.Font.Color.RGB = $WHITE; $r.ParagraphFormat.Alignment = 1
TB $s 48 492 864 14 'Kans en impact zijn een inschatting van de groep (aanname), te valideren met pilotdata. Privacy is een vrijgavevoorwaarde: privacytoets vóór cloud-uitwisseling (APO14). Poorten G0–G3: governancevoorstel; golven: business case v5.' 8 $MUTED | Out-Null
TB $s 48 512 600 14 'Buderus · Point of View voor de Raad van Bestuur · Groep 3' 9 $MUTED | Out-Null

$s.NotesPage.Shapes.Placeholders.Item(2).TextFrame.TextRange.Text = @'
Lees de matrix van rechtsboven naar linksonder. Rechtsboven (rood) staan de risico's die we eerst aanpakken: een cyberaanval via de OT/IT-grens (1), productiestilstand door een koppeling of wijziging (2) en baten die niet aantoonbaar zijn (3). De nummers volgen de prioriteit: 1 is het urgentst.
Elke mitigatie heeft een vaste plek. In de architectuur: OT-DMZ, lokale besturing, edge-buffering, open standaarden. In het programma: de drie golven uit de business case (2027 pilot + 2 fabrieken, 2028 standaardlijnen, 2029 legacy), de poorten G0-G3 en de SAFe-release train met digital champions.
Kans en impact zijn onze inschatting; de case geeft geen pilotcijfers. De COBIT-codes sluiten aan op de risicoanalyse van de groep (materials/group-drafts/risicoanalyse-it-ot-governance.md).
'@

$pres.SaveAs($Out, 24)
$s.Export($Png, 'PNG', 1920, 1080)
$pres.Close()
"saved $Out"
