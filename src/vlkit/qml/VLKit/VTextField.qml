import QtQuick
import QtQuick.Controls

// Themed single-line text field.
TextField {
	id: control

	implicitHeight: Theme.controlHeight
	leftPadding: 9
	rightPadding: 9
	topPadding: 0
	bottomPadding: 0
	verticalAlignment: TextInput.AlignVCenter
	font.pixelSize: Theme.fontNormal
	color: Theme.text
	placeholderTextColor: Theme.faint
	selectionColor: Theme.accentStrong
	selectedTextColor: "#ffffff"
	selectByMouse: true

	background: Rectangle {
		radius: Theme.radius
		color: control.activeFocus ? Theme.inputFocused : Theme.input
		border.color: control.activeFocus ? Theme.accent
			: control.hovered ? Theme.borderStrong : Theme.border
	}
}
