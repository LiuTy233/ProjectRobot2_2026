# Code

## MakeCode project

The robot program is a MakeCode for micro:bit project called **Face**. It uses the **K210 vision module** extension.

Program structure:

- On start: initialise the K210 extension, enable the built-in speaker, set `face = -2`, clear the screen.
- Forever loop 1: `face = face_reg()`; if `face >= 0`, `showNumber(face)`.
- Forever loop 2: if `face == 0` play the power-up melody; if `face == 1` jump up; if `face == 2` jump down; clear the screen.

![JavaScript view](../figures/fig_code.png)

**Export before submission:** in MakeCode choose *Download* for `Face.hex`, and copy the JavaScript view to `Face.js`. Place both files in this folder. The current repository does not contain the `.hex` because it is produced by the MakeCode editor.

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
