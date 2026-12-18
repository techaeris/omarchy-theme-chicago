// Chicago — Architectural Steel & Stone — Centered Steel & Limestone Lockscreen Design
// Built for Omarchy Lockscreen Explorer (io.github.sirjul1337.lock-explorer).
// Features a centered Carved Limestone clock framed by Hancock-style X-braced
// corner brackets and the 4 Chicago municipal 6-pointed stars on Midnight River (#141924).
// Edit here or with:
//   omarchy-shell lock editDesign my-chicagosteel
import QtQuick
import QtQuick.Effects
import Quickshell
import qs.Commons
import "../plugins/io.github.sirjul1337.lock-explorer/designs"

DesignBase {
  id: lock
  inputItem: field.input
  chromeRadius: 2

  // Chicago — Architectural Steel & Stone Palette
  readonly property color midnightRiver: "#141924"
  readonly property color hancockSteel: "#1c1e24"
  readonly property color rivetedBeam: "#2a2f3a"
  readonly property color darkIron: "#3a3e47"
  readonly property color cardSurface: Qt.rgba(20 / 255, 25 / 255, 36 / 255, 0.90)
  readonly property color inputFill: Qt.rgba(28 / 255, 30 / 255, 36 / 255, 0.94)
  readonly property color softShadow: Qt.rgba(6 / 255, 8 / 255, 14 / 255, 0.56)
  readonly property color limestoneLight: "#d8d9d4"
  readonly property color daylightStone: "#f0f0ec"
  readonly property color limestoneGrey: "#9ca1a8"
  readonly property color riverSunset: "#e2714a"
  readonly property color starTerracotta: "#f08660"
  readonly property color brassGlow: "#e59b48"
  readonly property color municipalBlue: "#41829e"
  readonly property color brightBlue: "#5a9cb8"

  readonly property string monoFont: {
    var fams = Qt.fontFamilies()
    var preferred = ["JetBrainsMono Nerd Font", "Adwaita Mono", "Liberation Mono", "DejaVu Sans Mono"]
    for (var i = 0; i < preferred.length; i++) {
      if (fams.indexOf(preferred[i]) !== -1) return preferred[i]
    }
    return "monospace"
  }

  property bool useImperial: true

  function parseWeatherUnit(jsonText) {
    try {
      var cfg = JSON.parse(jsonText)
      if (cfg && Array.isArray(cfg.plugins)) {
        for (var i = 0; i < cfg.plugins.length; i++) {
          var p = cfg.plugins[i]
          if (p && p.id === "io.github.sirjul1337.lock-explorer" && typeof p.weatherUnit === "string") {
            var pu = p.weatherUnit.toLowerCase()
            if (pu === "metric" || pu === "c") return false
            if (pu === "imperial" || pu === "f") return true
          }
        }
      }
      var layout = cfg && cfg.bar && cfg.bar.layout
      if (layout && typeof layout === "object") {
        var zones = Object.keys(layout)
        for (var z = 0; z < zones.length; z++) {
          var list = layout[zones[z]]
          if (!Array.isArray(list)) continue
          for (var j = 0; j < list.length; j++) {
            var entry = list[j]
            if (entry && entry.id === "omarchy.weather" && typeof entry.unit === "string") {
              var u = entry.unit.toLowerCase()
              if (u === "metric") return false
              if (u === "imperial") return true
            }
          }
        }
      }
    } catch (e) {}
    return true
  }

  CappedFile {
    path: Quickshell.env("HOME") + "/.config/omarchy/shell.json"
    maxBytes: 65536
    onLoaded: lock.useImperial = lock.parseWeatherUnit(text())
  }

  LiveWeather {
    id: weather
    lock: lock
  }

  readonly property string weatherTemp: weather.current
    ? (lock.useImperial ? weather.current.temp_F + "°F" : weather.current.temp_C + "°C")
    : ""
  readonly property string weatherDisplay: weatherTemp.length > 0
    ? (weather.condition.length > 0 ? weatherTemp + "  //  " + weather.condition.toUpperCase() : weatherTemp)
    : ""

  readonly property bool activeInput: lock.authenticatingPassword || lock.passwordText.length > 0

  // 1. Active Chicago wallpaper with deep Midnight River twilight depth
  Wallpaper {
    anchors.fill: parent
    lock: lock
    blur: 0.08
    dim: 0.16
    contrast: 0.04
    vignette: true
    vignetteTop: 0.24
    vignetteMiddle: 0.04
    vignetteBottom: 0.34
  }

  MouseArea {
    anchors.fill: parent
    hoverEnabled: true
    onClicked: { lock.wakeRequested(); lock.forcePasswordFocus() }
    onPositionChanged: lock.wakeRequested()
  }

  // 2. Centered Architectural Steel & Limestone Clock Card with Hancock X-Braced Corner Brackets
  Rectangle {
    id: steelCard
    visible: !lock.hideTime
    anchors.horizontalCenter: parent.horizontalCenter
    anchors.bottom: authStack.top
    anchors.bottomMargin: Math.round(Math.max(36, Math.min(72, lock.height * 0.056)))
    width: Math.max(clockCol.implicitWidth + 168, 590)
    height: clockCol.implicitHeight + 84
    radius: 2
    color: lock.cardSurface
    border.width: 2
    border.color: lock.darkIron
    clip: true

    layer.enabled: true
    layer.effect: MultiEffect {
      shadowEnabled: true
      shadowColor: lock.softShadow
      shadowBlur: 0.72
      shadowVerticalOffset: 10
    }

    // Inner Riveted Beam hairline border
    Rectangle {
      anchors.fill: parent
      anchors.margins: 8
      radius: 1
      color: "transparent"
      border.width: 1
      border.color: lock.withAlpha(lock.municipalBlue, 0.42)
    }

    // Hancock-Style X-Braced Corner Brackets (Canvas drawn strictly in the 4 outer corners)
    Canvas {
      id: hancockCorners
      anchors.fill: parent
      onPaint: {
        var ctx = getContext("2d")
        ctx.clearRect(0, 0, width, height)
        var s = 26
        var pad = 14
        var corners = [
          [pad, pad],
          [width - pad - s, pad],
          [pad, height - pad - s],
          [width - pad - s, height - pad - s]
        ]
        for (var i = 0; i < corners.length; i++) {
          var cx = corners[i][0]
          var cy = corners[i][1]
          ctx.fillStyle = "rgba(42, 47, 58, 0.72)"
          ctx.fillRect(cx, cy, s, s)
          ctx.strokeStyle = "#3a3e47"
          ctx.lineWidth = 1.5
          ctx.strokeRect(cx, cy, s, s)
          // Diagonal Hancock X-brace inside corner steel gusset
          ctx.beginPath()
          ctx.moveTo(cx + 2, cy + 2)
          ctx.lineTo(cx + s - 2, cy + s - 2)
          ctx.moveTo(cx + s - 2, cy + 2)
          ctx.lineTo(cx + 2, cy + s - 2)
          ctx.strokeStyle = "#9ca1a8"
          ctx.lineWidth = 1.4
          ctx.stroke()
          // Center terracotta rivet
          ctx.fillStyle = "#e2714a"
          ctx.fillRect(cx + s / 2 - 2, cy + s / 2 - 2, 4, 4)
        }
      }
      onWidthChanged: requestPaint()
      onHeightChanged: requestPaint()
    }

    Column {
      id: clockCol
      anchors.centerIn: parent
      spacing: 10

      // Architectural eyebrow
      Row {
        anchors.horizontalCenter: parent.horizontalCenter
        spacing: 14

        Rectangle {
          width: 28; height: 2
          anchors.verticalCenter: parent.verticalCenter
          color: lock.municipalBlue
        }

        Text {
          text: "CHICAGO  //  ARCHITECTURAL STEEL & STONE"
          textFormat: Text.PlainText
          color: lock.limestoneGrey
          font.family: lock.monoFont
          font.pixelSize: Math.round(Style.font.baseSize * 0.86)
          font.weight: Font.Bold
          font.letterSpacing: 3.0
        }

        Rectangle {
          width: 28; height: 2
          anchors.verticalCenter: parent.verticalCenter
          color: lock.municipalBlue
        }
      }

      // Centered Carved Limestone Clock with River Sunset Colon
      Row {
        anchors.horizontalCenter: parent.horizontalCenter
        spacing: 8

        Text {
          text: lock.clock("HH")
          textFormat: Text.PlainText
          color: lock.daylightStone
          font.family: lock.monoFont
          font.pixelSize: Math.round(Style.font.baseSize * 7.6)
          font.weight: Font.ExtraBold
          font.letterSpacing: 6
        }

        Text {
          text: ":"
          textFormat: Text.PlainText
          color: lock.riverSunset
          font.family: lock.monoFont
          font.pixelSize: Math.round(Style.font.baseSize * 7.0)
          font.weight: Font.Bold
          anchors.verticalCenter: parent.verticalCenter
        }

        Text {
          text: lock.clock("mm")
          textFormat: Text.PlainText
          color: lock.limestoneLight
          font.family: lock.monoFont
          font.pixelSize: Math.round(Style.font.baseSize * 7.6)
          font.weight: Font.ExtraBold
          font.letterSpacing: 6
        }
      }

      // 4 Chicago Municipal 6-Pointed Stars flanked by Twin Municipal Blue Bars
      Canvas {
        anchors.horizontalCenter: parent.horizontalCenter
        width: 340
        height: 28
        onPaint: {
          var ctx = getContext("2d")
          ctx.clearRect(0, 0, width, height)
          // Twin Municipal Blue flag bars
          ctx.fillStyle = "#41829e"
          ctx.fillRect(10, 2, width - 20, 2.5)
          ctx.fillRect(10, height - 4.5, width - 20, 2.5)

          // Four sharp 6-pointed terracotta Chicago stars
          var xs = [88, 142, 198, 252]
          var cy = height / 2
          var rOut = 7.2
          var rIn = 2.9
          ctx.fillStyle = "#e2714a"
          for (var s = 0; s < xs.length; s++) {
            ctx.beginPath()
            for (var k = 0; k < 12; k++) {
              var ang = (-90 + k * 30) * Math.PI / 180
              var rad = (k % 2 === 0) ? rOut : rIn
              var px = xs[s] + rad * Math.cos(ang)
              var py = cy + rad * Math.sin(ang)
              if (k === 0) ctx.moveTo(px, py)
              else ctx.lineTo(px, py)
            }
            ctx.closePath()
            ctx.fill()
          }
        }
      }

      // Date readout
      Text {
        anchors.horizontalCenter: parent.horizontalCenter
        topPadding: 2
        text: (lock.date("dddd") + "  •  " + lock.date("MMMM d, yyyy")).toUpperCase()
        textFormat: Text.PlainText
        color: lock.limestoneLight
        font.family: lock.monoFont
        font.pixelSize: Math.round(Style.font.baseSize * 1.02)
        font.weight: Font.DemiBold
        font.letterSpacing: 2.6
      }

      // Live weather readout
      Text {
        visible: lock.weatherDisplay.length > 0
        anchors.horizontalCenter: parent.horizontalCenter
        topPadding: 2
        text: lock.weatherDisplay
        textFormat: Text.PlainText
        color: lock.brightBlue
        font.family: lock.monoFont
        font.pixelSize: Math.round(Style.font.baseSize * 0.92)
        font.weight: Font.DemiBold
        font.letterSpacing: 2.0
      }
    }
  }

  // 3. Centered Midnight River Password Field & Status Strip
  Column {
    id: authStack
    anchors.horizontalCenter: parent.horizontalCenter
    anchors.verticalCenter: parent.verticalCenter
    anchors.verticalCenterOffset: Math.round(lock.height * 0.16)
    spacing: 14

    PasswordField {
      id: field
      lock: lock
      anchors.horizontalCenter: parent.horizontalCenter
      width: 376
      height: 50
      radius: 2
      outlineThickness: 2
      showLockGlyph: false
      shakeOnFail: true
      textAlignment: TextInput.AlignHCenter
      placeholder: lock.tr("ENTER PASSCODE")
      color: lock.inputFill
      textColor: lock.daylightStone
      mutedColor: lock.limestoneGrey
      accentColor: lock.riverSunset
      errorColor: lock.starTerracotta
      outlineColor: lock.activeInput ? lock.riverSunset : lock.darkIron
      outlineErrorColor: lock.starTerracotta
    }

    Binding {
      target: field.input
      property: "color"
      value: field.revealed ? lock.daylightStone : lock.limestoneLight
    }

    Rectangle {
      anchors.horizontalCenter: parent.horizontalCenter
      opacity: lock.snapshotMode ? 0 : 1
      width: statusText.implicitWidth + 32
      height: 28
      radius: 2
      color: lock.cardSurface
      border.width: 1
      border.color: lock.failedAttempts > 0 ? lock.riverSunset : lock.withAlpha(lock.municipalBlue, 0.55)

      Text {
        id: statusText
        anchors.centerIn: parent
        text: lock.failedAttempts > 0
          ? lock.tr(lock.failedAttempts === 1 ? "1 AUTHENTICATION FAILURE" : "%1 AUTHENTICATION FAILURES").arg(lock.failedAttempts)
          : (lock.userName.toUpperCase() + "  //  41.88°N 87.63°W  •  PRESS ENTER")
        textFormat: Text.PlainText
        color: lock.failedAttempts > 0 ? lock.starTerracotta : lock.limestoneGrey
        font.family: lock.monoFont
        font.pixelSize: Math.round(Style.font.baseSize * 0.84)
        font.weight: Font.Bold
        font.letterSpacing: 2.2
      }
    }
  }
}
