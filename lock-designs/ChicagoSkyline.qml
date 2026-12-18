// Chicago — Architectural Steel & Stone — Asymmetric Skyline Spec Lockscreen Design
// Built for Omarchy Lockscreen Explorer (io.github.sirjul1337.lock-explorer).
// Anchored bottom-left with an architectural elevation readout, Hancock steel
// vertical spine, River Sunset (#e2714a) & Municipal Blue (#41829e) accents,
// and Carved Limestone typography.
// Edit here or with:
//   omarchy-shell lock editDesign my-chicagoskyline
import QtQuick
import QtQuick.Effects
import Quickshell
import qs.Commons
import "../plugins/io.github.sirjul1337.lock-explorer/designs"

DesignBase {
  id: lock
  inputItem: field.input
  chromeRadius: 2

  readonly property int marginX: Math.round(Math.max(48, width * 0.052))
  readonly property int marginY: Math.round(Math.max(44, height * 0.062))
  readonly property int panelWidth: Math.min(460, Math.round(width * 0.33))

  // Chicago — Architectural Steel & Stone Palette
  readonly property color midnightRiver: "#141924"
  readonly property color hancockSteel: "#1c1e24"
  readonly property color rivetedBeam: "#2a2f3a"
  readonly property color darkIron: "#3a3e47"
  readonly property color hudPanel: Qt.rgba(20 / 255, 25 / 255, 36 / 255, 0.91)
  readonly property color steelStrip: Qt.rgba(28 / 255, 30 / 255, 36 / 255, 0.95)
  readonly property color softShadow: Qt.rgba(5 / 255, 7 / 255, 12 / 255, 0.56)
  readonly property color limestoneLight: "#d8d9d4"
  readonly property color daylightStone: "#f0f0ec"
  readonly property color limestoneGrey: "#9ca1a8"
  readonly property color riverSunset: "#e2714a"
  readonly property color starTerracotta: "#f08660"
  readonly property color brassGlow: "#e59b48"
  readonly property color municipalBlue: "#41829e"
  readonly property color brightBlue: "#5a9cb8"
  readonly property color oxidizedCopper: "#5c8c72"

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
    ? (weather.condition.length > 0 ? weatherTemp + "  •  " + weather.condition.toUpperCase() : weatherTemp)
    : ""

  readonly property bool activeInput: lock.authenticatingPassword || lock.passwordText.length > 0

  // 1. Crisp Chicago wallpaper backdrop (minimal blur so architectural photography stays vivid)
  Wallpaper {
    anchors.fill: parent
    lock: lock
    blur: 0.03
    dim: 0.10
    contrast: 0.03
    vignette: true
    vignetteTop: 0.16
    vignetteMiddle: 0.0
    vignetteBottom: 0.28
  }

  MouseArea {
    anchors.fill: parent
    hoverEnabled: true
    onClicked: { lock.wakeRequested(); lock.forcePasswordFocus() }
    onPositionChanged: lock.wakeRequested()
  }

  // 2. Top-Left Architectural Coordinates & Municipal Status Badge
  Rectangle {
    anchors.left: parent.left
    anchors.top: parent.top
    anchors.leftMargin: lock.marginX
    anchors.topMargin: Math.round(lock.marginY * 0.78)
    opacity: lock.snapshotMode ? 0 : 1
    width: topBadgeRow.implicitWidth + 28
    height: 32
    radius: 2
    color: lock.hudPanel
    border.width: 1
    border.color: lock.darkIron

    Rectangle {
      anchors.left: parent.left
      anchors.top: parent.top
      anchors.bottom: parent.bottom
      width: 4
      color: lock.activeInput ? lock.riverSunset : lock.municipalBlue
    }

    Row {
      id: topBadgeRow
      anchors.centerIn: parent
      anchors.horizontalCenterOffset: 2
      spacing: 10

      Rectangle {
        width: 7
        height: 7
        anchors.verticalCenter: parent.verticalCenter
        color: lock.riverSunset
      }

      Text {
        text: lock.fingerprintConfigured ? "󰆠" : "󰌾"
        textFormat: Text.PlainText
        color: lock.brightBlue
        font.family: Style.font.family
        font.pixelSize: Style.font.subtitle
        anchors.verticalCenter: parent.verticalCenter
      }

      Text {
        text: lock.fingerprintConfigured
          ? lock.fingerprintHint(lock.tr("BIOMETRIC READY")).toUpperCase()
          : "CHICAGO  //  41.88°N 87.63°W  //  LOOP SPEC"
        textFormat: Text.PlainText
        color: lock.limestoneLight
        font.family: lock.monoFont
        font.pixelSize: Math.round(Style.font.baseSize * 0.86)
        font.weight: Font.Bold
        font.letterSpacing: 2.2
        anchors.verticalCenter: parent.verticalCenter
      }
    }
  }

  // 3. Asymmetric Bottom-Left Architectural Steel & Limestone Spec Column
  Rectangle {
    id: hudBlock
    anchors.left: parent.left
    anchors.bottom: parent.bottom
    anchors.leftMargin: lock.marginX
    anchors.bottomMargin: lock.marginY
    width: lock.panelWidth
    height: blockCol.implicitHeight + 52
    radius: 2
    color: lock.hudPanel
    border.width: 2
    border.color: lock.darkIron

    layer.enabled: true
    layer.effect: MultiEffect {
      shadowEnabled: true
      shadowColor: lock.softShadow
      shadowBlur: 0.68
      shadowVerticalOffset: 10
    }

    // Left vertical structural steel spine (Municipal Blue -> River Sunset when typing)
    Rectangle {
      anchors.left: parent.left
      anchors.top: parent.top
      anchors.bottom: parent.bottom
      anchors.margins: 5
      width: 4
      color: lock.activeInput ? lock.riverSunset : lock.municipalBlue
    }

    // Inner hairline frame
    Rectangle {
      anchors.fill: parent
      anchors.margins: 5
      color: "transparent"
      border.width: 1
      border.color: lock.withAlpha(lock.rivetedBeam, 0.90)
    }

    // Top-right & bottom-right architectural registration pips
    Rectangle { x: parent.width - 14; y: 10; width: 5; height: 5; color: lock.riverSunset }
    Rectangle { x: parent.width - 14; y: parent.height - 15; width: 5; height: 5; color: lock.municipalBlue }

    Column {
      id: blockCol
      anchors.left: parent.left
      anchors.right: parent.right
      anchors.verticalCenter: parent.verticalCenter
      anchors.leftMargin: 28
      anchors.rightMargin: 24
      spacing: 12

      // Header elevation row
      Row {
        visible: !lock.hideTime
        width: parent.width
        spacing: 10

        Rectangle {
          width: 6
          height: 6
          anchors.verticalCenter: parent.verticalCenter
          color: lock.riverSunset
        }

        Text {
          text: "STEEL & STONE // ELEVATION"
          textFormat: Text.PlainText
          color: lock.limestoneGrey
          font.family: lock.monoFont
          font.pixelSize: Math.round(Style.font.baseSize * 0.82)
          font.weight: Font.Bold
          font.letterSpacing: 2.4
        }

        Item { width: 6; height: 1 }

        Text {
          text: "1837"
          textFormat: Text.PlainText
          color: lock.brightBlue
          font.family: lock.monoFont
          font.pixelSize: Math.round(Style.font.baseSize * 0.82)
          font.weight: Font.Bold
          font.letterSpacing: 2.2
        }
      }

      // Large Daylight Stone Clock (HH:mm)
      Text {
        visible: !lock.hideTime
        width: parent.width
        text: lock.clock("HH:mm")
        textFormat: Text.PlainText
        color: lock.daylightStone
        font.family: lock.monoFont
        font.pixelSize: Math.round(Style.font.baseSize * 5.6)
        font.weight: Font.ExtraBold
        font.letterSpacing: 5
        minimumPixelSize: 28
        fontSizeMode: Text.HorizontalFit
        lineHeight: 0.94
      }

      // Architectural Steel & 4-Star Telemetry Strip
      Rectangle {
        visible: !lock.hideTime
        width: parent.width
        height: 28
        color: lock.steelStrip
        border.width: 1
        border.color: lock.darkIron

        // Left Municipal Blue + River Sunset structural bars
        Row {
          anchors.left: parent.left
          anchors.leftMargin: 10
          anchors.verticalCenter: parent.verticalCenter
          spacing: 5

          Rectangle { width: 4; height: 14; color: lock.municipalBlue }
          Rectangle { width: 3; height: 14; color: lock.riverSunset }
          Rectangle { width: 2; height: 14; color: lock.brassGlow }

          Item { width: 4; height: 1 }

          Text {
            text: "HANCOCK #1C1E24"
            textFormat: Text.PlainText
            color: lock.limestoneLight
            font.family: lock.monoFont
            font.pixelSize: Math.round(Style.font.baseSize * 0.72)
            font.weight: Font.Bold
            font.letterSpacing: 1.6
            anchors.verticalCenter: parent.verticalCenter
          }
        }

        // Right-aligned 4 Chicago star pips & status dots
        Row {
          anchors.right: parent.right
          anchors.rightMargin: 10
          anchors.verticalCenter: parent.verticalCenter
          spacing: 6

          Text {
            text: "✶ ✶ ✶ ✶"
            textFormat: Text.PlainText
            color: lock.riverSunset
            font.family: lock.monoFont
            font.pixelSize: Math.round(Style.font.baseSize * 0.76)
            font.weight: Font.Bold
            anchors.verticalCenter: parent.verticalCenter
          }

          Rectangle { width: 5; height: 5; anchors.verticalCenter: parent.verticalCenter; color: lock.municipalBlue }
          Rectangle { width: 5; height: 5; anchors.verticalCenter: parent.verticalCenter; color: lock.oxidizedCopper }
          Rectangle { width: 5; height: 5; anchors.verticalCenter: parent.verticalCenter; color: lock.brassGlow }
        }
      }

      // Date + live weather column
      Column {
        visible: !lock.hideTime
        spacing: 3

        Text {
          text: (lock.date("dddd") + "  //  " + lock.date("d MMM yyyy")).toUpperCase()
          textFormat: Text.PlainText
          color: lock.limestoneLight
          font.family: lock.monoFont
          font.pixelSize: Math.round(Style.font.baseSize * 0.94)
          font.weight: Font.DemiBold
          font.letterSpacing: 2.0
        }

        Text {
          visible: lock.weatherDisplay.length > 0
          text: lock.weatherDisplay
          textFormat: Text.PlainText
          color: lock.brightBlue
          font.family: lock.monoFont
          font.pixelSize: Style.font.bodySmall
          font.weight: Font.DemiBold
          font.letterSpacing: 1.8
        }
      }

      // Hancock Steel password field
      PasswordField {
        id: field
        lock: lock
        width: parent.width
        height: 46
        radius: 2
        outlineThickness: 2
        showLockGlyph: true
        shakeOnFail: true
        textAlignment: TextInput.AlignLeft
        placeholder: lock.tr("PASSCODE")
        color: lock.steelStrip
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

      // Footer status row
      Row {
        width: parent.width
        spacing: 8
        opacity: lock.snapshotMode ? 0 : 1

        Rectangle {
          width: 12
          height: 2
          anchors.verticalCenter: parent.verticalCenter
          color: lock.failedAttempts > 0 ? lock.starTerracotta : lock.riverSunset
        }

        Text {
          text: lock.failedAttempts > 0
            ? lock.tr(lock.failedAttempts === 1 ? "1 AUTHENTICATION FAILURE" : "%1 AUTHENTICATION FAILURES").arg(lock.failedAttempts)
            : (lock.userName.toUpperCase() + "  •  UNLOCK / ENTER")
          textFormat: Text.PlainText
          color: lock.failedAttempts > 0 ? lock.starTerracotta : lock.limestoneGrey
          font.family: lock.monoFont
          font.pixelSize: Style.font.bodySmall
          font.weight: Font.DemiBold
          font.letterSpacing: 1.6
        }
      }
    }
  }
}
