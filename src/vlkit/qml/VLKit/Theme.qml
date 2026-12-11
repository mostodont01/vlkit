pragma Singleton
import QtQuick

// VL's design tokens (github.com/mostodont01/vl), shared by every app.
QtObject {
	// Surfaces
	readonly property color background: "#17191d"
	readonly property color panel: "#202329"
	readonly property color panelRaised: "#282c33"
	readonly property color input: "#1d2025"
	readonly property color inputFocused: "#15171b"
	readonly property color border: "#383d46"
	readonly property color borderStrong: "#4a515c"

	// Text
	readonly property color text: "#e3e7ed"
	readonly property color muted: "#929ba8"
	readonly property color faint: "#687280"

	// Meaning
	readonly property color accent: "#72a7ff"
	readonly property color accentStrong: "#3b6fd4"
	readonly property color ok: "#6fcf97"
	readonly property color warn: "#e5b567"
	readonly property color error: "#f28b82"
	readonly property color check: "#b69cf0"

	// Buttons: normal / primary / danger
	readonly property color button: "#2a2f37"
	readonly property color buttonBorder: "#3d434d"
	readonly property color primary: "#3b6fd4"
	readonly property color primaryBorder: "#5a8be6"
	readonly property color danger: "#3a2427"
	readonly property color dangerBorder: "#6b3238"
	readonly property color dangerText: "#fca5a5"

	// Sizes
	readonly property int radius: 5
	readonly property int controlHeight: 28
	readonly property int spacing: 8
	readonly property int fontSmall: 11
	readonly property int fontNormal: 12
	readonly property int fontTitle: 15
}
