// Uncompressed tar (ustar + pax for long paths) built from File objects. The Blob references the files,
// so nothing is read into memory before the upload streams it.

const enc = new TextEncoder();

function header(name, size, type = "0") {
  const h = new Uint8Array(512);
  const put = (str, off, len) => h.set(enc.encode(str).slice(0, len), off);
  const oct = (n, off, len) => put(n.toString(8).padStart(len - 1, "0") + "\0", off, len);
  let prefix = "";
  let base = name;
  if (enc.encode(name).length > 100) {
    // split at a "/" so that name <= 100 and prefix <= 155 bytes; the caller adds a pax header otherwise
    const i = name.lastIndexOf("/", name.length - 1);
    prefix = name.slice(0, i);
    base = name.slice(i + 1);
  }
  put(base, 0, 100);
  oct(0o644, 100, 8);
  oct(0, 108, 8);
  oct(0, 116, 8);
  oct(size, 124, 12);
  oct(Math.floor(Date.now() / 1000), 136, 12);
  h.fill(32, 148, 156); // checksum field counts as spaces
  put(type, 156, 1);
  put("ustar\0", 257, 6);
  put("00", 263, 2);
  put(prefix, 345, 155);
  let sum = 0;
  for (const b of h) sum += b;
  put(sum.toString(8).padStart(6, "0") + "\0 ", 148, 8);
  return h;
}

function fitsUstar(name) {
  const bytes = enc.encode(name).length;
  if (bytes <= 100) return true;
  const i = name.lastIndexOf("/");
  return i > 0 && enc.encode(name.slice(i + 1)).length <= 100 && enc.encode(name.slice(0, i)).length <= 155;
}

function paxRecord(key, value) {
  // "<length> key=value\n", where <length> counts its own digits
  const b = enc.encode(` ${key}=${value}\n`).length;
  let len = b;
  for (;;) {
    const total = b + String(len).length;
    if (total === len) break;
    len = total;
  }
  return enc.encode(`${len} ${key}=${value}\n`);
}

const pad = (size) => new Uint8Array((512 - (size % 512)) % 512);

// entries: [{ path, file }] -> Blob
export function buildTar(entries) {
  const parts = [];
  for (const { path, file } of entries) {
    if (!fitsUstar(path)) {
      const rec = paxRecord("path", path);
      parts.push(header(`PaxHeader/${path.slice(-80).replace(/^[^/]*\//, "")}`, rec.length, "x"), rec, pad(rec.length));
      parts.push(header(path.slice(-100).replace(/^\/+/, ""), file.size));
    } else {
      parts.push(header(path, file.size));
    }
    parts.push(file, pad(file.size));
  }
  parts.push(new Uint8Array(1024)); // two empty blocks end the archive
  return new Blob(parts, { type: "application/x-tar" });
}
