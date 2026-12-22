/* SPDX-License-Identifier: GPL-3.0-or-later */
/* SPDX-FileCopyrightText: 2026 lori28167 */
#ifndef A2DP_CODEC_SSC_H
#define A2DP_CODEC_SSC_H

/* Device setting (WirePlumber monitor.bluez.rules): highest preset to use, named as in SSC_PRESET */
#define SSC_KEY_MAX_PRESET		"bluez5.a2dp.ssc.max-preset"

#define SSC_ABR_QUEUE_PACKETS		3
#define SSC_ABR_REDUCE_COOLDOWN		28
#define SSC_ABR_INCREASE_HOLD		556

#endif
