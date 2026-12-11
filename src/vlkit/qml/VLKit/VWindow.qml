import QtQuick
import QtQuick.Controls

// The app window with VL's colours and a built-in toast: call toast("Saved").
ApplicationWindow {
	id: window

	function toast(message) { toastItem.show(message) }

	width: 1200
	height: 800
	minimumWidth: 640
	minimumHeight: 420
	color: Theme.background

	palette.window: Theme.panel
	palette.windowText: Theme.text
	palette.base: Theme.panelRaised
	palette.alternateBase: Theme.panel
	palette.text: Theme.text
	palette.button: Theme.panelRaised
	palette.buttonText: Theme.text
	palette.highlight: Theme.accent
	palette.highlightedText: "#101722"
	palette.mid: Theme.border
	palette.light: "#343943"
	palette.dark: "#15171b"
	palette.placeholderText: Theme.muted
	palette.toolTipBase: Theme.panelRaised
	palette.toolTipText: Theme.text

	Toast {
		id: toastItem
		z: 1000
		anchors.horizontalCenter: parent.horizontalCenter
		anchors.bottom: parent.bottom
		anchors.bottomMargin: 24
	}
}
