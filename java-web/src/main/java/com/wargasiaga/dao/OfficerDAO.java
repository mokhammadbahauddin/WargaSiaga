package com.wargasiaga.dao;

import com.wargasiaga.model.Officer;
import com.wargasiaga.util.DBConnection;

import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.SQLException;

/**
 * Data Access Object untuk Otentikasi Petugas Satgas.
 * Dipegang oleh Anggota 3.
 */
public class OfficerDAO {

    public Officer validateOfficer(String username, String password) {
        String sql = "SELECT * FROM officers WHERE username = ? AND password = ?";
        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {

            ps.setString(1, username);
            ps.setString(2, password);

            try (ResultSet rs = ps.executeQuery()) {
                if (rs.next()) {
                    return new Officer(
                            rs.getLong("id"),
                            rs.getString("username"),
                            rs.getString("password"),
                            rs.getString("nama_lengkap"),
                            rs.getString("nip"),
                            rs.getString("department"),
                            rs.getString("rank")
                    );
                }
            }
        } catch (SQLException e) {
            e.printStackTrace();
        }
        return null;
    }
}
