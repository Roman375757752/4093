plain_password = generate_password(10)
new_user = User(
    username=f'reader{reader_id}',
    password_hash=generate_password_hash(plain_password),
    role='reader',
    linked_id=reader_id,
)
db.session.add(new_user)
db.session.commit()
