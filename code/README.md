# Code

## MakeCode project

The robot program is a MakeCode for micro:bit project called **Face**. It uses the **K210 vision module** extension.

Program structure:

- On start: initialise the K210 extension, enable the built-in speaker, set `face = -2`, clear the screen.
- Forever loop 1: `face = face_reg()`; if `face >= 0`, `showNumber(face)`.
- Forever loop 2: if `face == 0` play the power-up melody; if `face == 1` jump up; if `face == 2` jump down; clear the screen.

![JavaScript view](../figures/fig_code.png)

The compiled program is included as `microbit-face-rec.hex`. The JavaScript view is shown above; if the project is edited, download a new `.hex` from MakeCode and replace this file.

## Hash program

`face_hash.py` implements the data-protection component on the PC:

- 16-byte random salt per record.
- `SHA-256(salt + face_id)`.
- Stores only the salt and the digest in `face_db.json`.
- Supports `--enroll`, `--verify`, `--list`, `--tamper`, `--demo`, `--serial PORT`.

```powershell
python face_hash.py --demo
```

`--serial` requires `pyserial`; it reads face IDs printed over serial. Without that connection, use `--demo`, which enrols IDs 0, 1 and 2 and shows the tamper test.

The program hashes the **face ID** returned by the robot. It does not encrypt the face templates stored inside the K210 firmware; that limitation is stated in the reports.
