#!/system/bin/sh
# minui opens at most 16 input devices (MAX_DEVICES) and KYT32 exposes 22,
# with the cyttsp5_mt touchscreen enumerated last. Drop every input node the
# recovery UI does not need so the touchscreen gets picked up.
for d in /sys/class/input/event*; do
    case "$(cat "$d/device/name")" in
        qpnp_pon|cyttsp5_mt|gpio-keys|*Jack*) ;;
        *) rm -f "/dev/input/${d##*/}" ;;
    esac
done
