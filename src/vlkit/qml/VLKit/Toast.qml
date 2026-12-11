import QtQuick

// A short message that appears and fades out by itself. Call show(text).
Rectangle {
	id: root

	property string text: label.text

	function show(message) {
		label.text = message
		fadeOut.stop()
		opacity = 1
		hideTimer.restart()
	}

	width: Math.min(label.implicitWidth + 24, 420)
	height: label.implicitHeight + 14
	radius: 4
	color: Theme.button
	border.color: "#454a54"
	opacity: 0
	visible: opacity > 0

	Text {
		id: label
		anchors.centerIn: parent
		width: Math.min(implicitWidth, 396)
		color: Theme.text
		font.pixelSize: Theme.fontSmall
		wrapMode: Text.WordWrap
	}

	Timer {
		id: hideTimer
		interval: 3500
		onTriggered: fadeOut.start()
	}

	NumberAnimation on opacity {
		id: fadeOut
		running: false
		to: 0
		duration: 400
	}
}
